"""Core Teeb plugins - converted from original actions."""

import os
import shlex
import sys
from pathlib import Path
from subprocess import Popen
from typing import Any

from send2trash import send2trash
from wand.color import Color
from wand.exceptions import WandRuntimeError
from wand.image import Image

from teeb import find
from teeb.cueparser import CueParser
from teeb.default import change_extension_mapping
from teeb.plugin import TeebPlugin
from teeb.prompt import prompt


class DeleteExtraFilesPlugin(TeebPlugin):
    """Plugin to delete extra files."""

    def get_name(self) -> str:
        return "delete_extra_files"

    def get_description(self) -> str:
        return "Delete extra files that don't belong in music directories"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        filepaths = find.extra_files(directory)
        if not filepaths:
            print(f"No extra files found in: {directory}")
        else:
            print(f"Found {len(filepaths)} extra files:")
            for path in filepaths:
                print(path)

            decision = prompt("Delete all extra files?", ["y", "n", "q"])
            if decision == "y":
                for path in filepaths:
                    try:
                        os.remove(path)
                    except OSError as err:
                        print(err)
                print("Deleted all extra files")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped deleting extra files")


class DeleteExtraTextFilesPlugin(TeebPlugin):
    """Plugin to delete extra text files."""

    def get_name(self) -> str:
        return "delete_extra_text_files"

    def get_description(self) -> str:
        return "Delete extra text files"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        filepaths = find.extra_text_files(directory)
        if not filepaths:
            print(f"No extra text files found in: {directory}")
        else:
            print(f"Found {len(filepaths)} extra text files:")
            for path in filepaths:
                print(path)

            decision = prompt("Delete all extra text files?", ["y", "n", "q"])
            if decision == "y":
                for path in filepaths:
                    try:
                        os.remove(path)
                    except OSError as err:
                        print(err)
                print("Deleted all extra text files")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped deleting extra text files")


class LowerExtensionsPlugin(TeebPlugin):
    """Plugin to convert file extensions to lowercase."""

    def get_name(self) -> str:
        return "lower_extentions"

    def get_description(self) -> str:
        return "Convert file extensions to lowercase"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        filepaths = find.files_with_upper_case_extension(directory)
        if not filepaths:
            print(f"No files found with upper case extensions in: {directory}")
        else:
            print(f"Found {len(filepaths)} files with upper case extensions:")
            for path in filepaths:
                print(path)

            decision = prompt("Change all extensions to lower case?", ["y", "n", "q"])
            if decision == "y":
                for path in filepaths:
                    extension = Path(path).suffix.lower()
                    new_path = path[: len(path) - len(extension)] + extension.lower()
                    try:
                        os.rename(path, new_path)
                    except OSError as err:
                        print(err)
                print("Changed extensions to lower case")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped changing extensions to lower case")


class NonAudioFilesToLowerCasePlugin(TeebPlugin):
    """Plugin to convert non-audio filenames to lowercase."""

    def get_name(self) -> str:
        return "non_audio_files_to_lower_case"

    def get_description(self) -> str:
        return "Convert non-audio filenames to lowercase"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        filepaths = find.non_audio_files_with_upper_case_characters(directory)
        if not filepaths:
            print(
                f"No non-audio files found with upper case characters in: {directory}"
            )
        else:
            print(f"Found {len(filepaths)} non-audio files with upper case charactres:")
            for path in filepaths:
                print(path)

            decision = prompt(
                "Change all non-audio file names to lower case?", ["y", "n", "q"]
            )
            if decision == "y":
                for path in filepaths:
                    new_name = Path(path).name.lower()
                    new_path = path[: len(path) - len(new_name)] + new_name
                    try:
                        os.rename(path, new_path)
                    except OSError as err:
                        print(err)
                print("Changed all non-audio file names to lower case")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped changing non-audio file names to lower case")


class ChangeExtensionsPlugin(TeebPlugin):
    """Plugin to change file extensions according to mapping."""

    def get_name(self) -> str:
        return "change_extensions"

    def get_description(self) -> str:
        return "Change file extensions according to predefined mapping"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        filepaths = find.files_to_change_extension(directory)
        if not filepaths:
            print(f"No files found to change extensions in: {directory}")
        else:
            print(
                f"Found {len(filepaths)} files to change extensions: {change_extension_mapping}"
            )
            for path in filepaths:
                print(path)

            decision = prompt("Change all extensions?", ["y", "n", "q"])
            if decision == "y":
                for path in filepaths:
                    extension = Path(path).suffix[1:].lower()
                    new_extension = change_extension_mapping[extension.lower()]
                    new_path = path[: len(path) - len(extension)] + new_extension
                    try:
                        os.rename(path, new_path)
                    except OSError as err:
                        print(err)
                print("Changed all extensions")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped changing extensions")


class ReplaceSpacesWithUnderscoresPlugin(TeebPlugin):
    """Plugin to replace spaces with underscores in filenames and directories."""

    def get_name(self) -> str:
        return "replace_spaces_with_underscores"

    def get_description(self) -> str:
        return "Replace spaces with underscores in filenames and directories"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        filepaths = find.directory_and_file_paths_with_spaces(directory)
        if not filepaths:
            print(f"No directories or files with white spaces found in: {directory}")
        else:
            print(f"Found {len(filepaths)} directories and files with white spaces")
            for path in filepaths:
                print(path)

            decision = prompt("Replace white spaces with underscores?", ["y", "n", "q"])
            if decision == "y":
                for path, folders, files in os.walk(directory):
                    for filename in files:
                        os.rename(
                            os.path.join(path, filename),
                            os.path.join(path, filename.replace(" ", "_")),
                        )
                    for idx in range(len(folders)):
                        new_name = folders[idx].replace(" ", "_")
                        try:
                            os.rename(
                                os.path.join(path, folders[idx]),
                                os.path.join(path, new_name),
                            )
                        except OSError as err:
                            print(err)
                        folders[idx] = new_name
                print("Replaced all white spaces with underscores")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped replacing white spaces with underscores")


class ConvertAlbumArtToJpgPlugin(TeebPlugin):
    """Plugin to convert album art files to JPG format."""

    def get_name(self) -> str:
        return "convert_album_art_to_jpg"

    def get_description(self) -> str:
        return "Convert album art files to JPG format"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        filepaths = find.album_art_files_to_convert(directory)
        if not filepaths:
            print("Non album art files found to convert to jpg")
        else:
            print(f"Found {len(filepaths)} album art files to convert to jpg")
            for path in filepaths:
                print(path)

            decision = prompt("Convert all album art to jpg?", ["y", "n", "q"])
            if decision == "y":
                for path in filepaths:
                    new_path = path[: len(path) - len(Path(path).suffix)] + ".jpg"
                    try:
                        with Image(filename=path) as image:
                            image.compression_quality = 90
                            print(
                                "Replacing transparent background with solid color if needed"
                            )
                            image.background_color = Color("white")
                            # image.alpha_channel = False
                            image.merge_layers("flatten")
                            image.save(filename=new_path)
                            try:
                                os.remove(path)
                            except OSError as err:
                                print(err)
                    except WandRuntimeError as err:
                        print(f"Failed to convert '{path}' to jpg because of: {err}")
                print("Converted all album art to jpg")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped converting all album art to jpg")


class MoveAlbumArtFilesToAlbumDirPlugin(TeebPlugin):
    """Plugin to move album art files to album directory."""

    def get_name(self) -> str:
        return "move_album_art_files_to_album_dir"

    def get_description(self) -> str:
        return "Move album art files from subdirectories to parent directory"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        art_directories = find.nested_album_art(directory)
        if art_directories["case1"]:
            print(
                f"Let's deal with {len(art_directories['case1'])} album art directories "
                "of first type"
            )
            decision = prompt(
                "Move all album art files to parent directory?", ["y", "n", "s", "q"]
            )
            if decision == "y":
                for art_dir in art_directories["case1"]:
                    sub_dir = art_dir["art_dir"]
                    parent = art_dir["parent_dir"]
                    for filename in art_dir["art_files"]:
                        ext = Path(filename).suffix
                        name = Path(filename).name.replace(ext, "")
                        old_path = os.path.join(sub_dir, filename)
                        new_path = os.path.join(parent, filename)
                        if name.isdigit():
                            print(
                                f"Numeric art file name: {name} will rename to "
                                f"'booklet-{filename}'"
                            )
                            new_path = os.path.join(parent, f"booklet-{filename}")
                        if os.path.exists(new_path):
                            print(f"File already exists: {new_path}")
                            old_size = Path(new_path).stat().st_size // 8
                            new_size = Path(old_path).stat().st_size // 8
                            if old_size != new_size:
                                replace_decision = prompt(
                                    f"Replace '{new_path}' ({new_size} bytes) with "
                                    f"'{old_path}' ({old_size} bytes)?",
                                    ["d", "y", "n", "s", "q"],
                                )
                                if replace_decision == "y":
                                    try:
                                        print(f"Moved '{new_path}' to trashbin")
                                        send2trash(new_path)
                                        os.rename(old_path, new_path)
                                        print(f"Moved '{old_path}' to '{new_path}'")
                                    except OSError as err:
                                        print(err)
                                elif replace_decision == "d":
                                    send2trash(old_path)
                                    print(f"Moved '{old_path}' to trashbin")
                                elif replace_decision == "q":
                                    print("Quit")
                                    sys.exit(0)
                                elif replace_decision == "s":
                                    print("Skip this step")
                                    return
                                else:
                                    continue
                            else:
                                send2trash(old_path)
                                print(
                                    f"Moved '{old_path}' to trashbin as it's the same "
                                    "size as the file with the same name in the parent "
                                    "directory"
                                )
                        else:
                            try:
                                os.rename(old_path, new_path)
                            except OSError as err:
                                print(err)

                    leftover_files = [
                        f
                        for f in os.listdir(sub_dir)
                        if os.path.isfile(os.path.join(sub_dir, f))
                    ]
                    if not leftover_files:
                        send2trash(sub_dir)
                        print(f"Moved empty art dir '{sub_dir}' to trashbin")
                    else:
                        print(
                            f"There are still files in album art directory '{sub_dir}': "
                            f"{leftover_files}"
                        )
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            elif decision == "s":
                print("Skip this step")
                return
        else:
            print("No album art directories of first type! :)")


class WhatToDoWithCuePlugin(TeebPlugin):
    """Plugin to handle CUE files."""

    def get_name(self) -> str:
        return "what_to_do_with_cue"

    def get_description(self) -> str:
        return "Process CUE files and associated audio files"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        cue_directories = find.cue_files_and_audio_files(directory)
        if not cue_directories:
            print(f"No cue files found in: {directory}")
        else:
            single_cue = [d for d in cue_directories if len(d.cues) == 1]
            multi_cue = [d for d in cue_directories if len(d.cues) > 1]
            print(
                f"Found {len(single_cue)} directories with single cue file & "
                f"{len(multi_cue)} directories with more than 1 cue file"
            )
            decision = prompt("Proceed with cue clean-up?", ["y", "n", "q"])
            if decision == "y":
                print("Let's start with directories containing more than 1 cue file")
                for cue_dir in multi_cue:
                    print(
                        f"\n\nThere are {len(cue_dir.audio_files)} audio files in "
                        f"{cue_dir.dir} and {len(cue_dir.cues)} CUE files"
                    )
                    for f in sorted(cue_dir.audio_files):
                        print(f"* {f}")
                    for cue_file in cue_dir.cues:
                        cue_path = os.path.join(cue_dir.dir, cue_file)
                        cue = CueParser(cue_path)
                        if "FILE" in cue.meta:
                            print(
                                f"'{cue_file}' refers to {len(cue.tracks)} tracks in 1 "
                                f"file: {cue.meta['FILE']}"
                            )
                        else:
                            print(
                                f"'{cue_file}' refers to {len(cue.tracks)} tracks in "
                                f"{len({t['FILE'] for t in cue.tracks})} file(s)"
                            )
                            print(
                                "Files:\n*",
                                "\n* ".join(
                                    {
                                        t.get("FILE", "NO FILE ENTRY!!!")
                                        for t in sorted(
                                            cue.tracks, key=lambda t: t["FILE"]
                                        )
                                    }
                                ),
                            )
                        print(
                            "Titles:\n*",
                            "\n* ".join(
                                t.get("TITLE", "NO TITLE ENTRY!!!")
                                for t in sorted(
                                    cue.tracks, key=lambda t: t["TRACK_NUM"]
                                )
                            ),
                        )

                    for cue_file in cue_dir.cues:
                        cue_path = os.path.join(cue_dir.dir, cue_file)

                        cue_decision = prompt(
                            f"What do you want to do with '{cue_file}'?",
                            ["d", "p", "s", "q"],
                        )

                        if cue_decision == "d":
                            send2trash(cue_path)
                            print(f"Moved '{cue_path}' to trash bin")
                        elif cue_decision == "p":
                            cmd = f"flacon -s {shlex.quote(cue_path)}"
                            return_code, std = self._process_command(cmd)
                            if return_code == 0:
                                print(f"Flacon successfully processed '{cue_path}'")
                                deleted_cue_decision = prompt(
                                    f"Delete '{cue_file}' and source audio?",
                                    ["d", "n", "s", "q"],
                                )
                                if deleted_cue_decision in ["d", "y"]:
                                    cue_path = os.path.join(cue_dir.dir, cue_file)
                                    cue = CueParser(cue_path)
                                    cue_audio_file = (
                                        cue.meta.get("FILE").replace(" ", "_").lower()
                                    )
                                    cue_audio_file_path = os.path.join(
                                        cue_dir.dir, cue_audio_file
                                    )
                                    if not os.path.exists(cue_audio_file_path):
                                        print(
                                            f"Couldn't find audio file '{cue_audio_file}'"
                                            f" specified in '{cue_file}'"
                                        )
                                        for audio_file in cue_dir.audio_files:
                                            delete_entry_audio_file = prompt(
                                                f"Delete '{audio_file}' and source audio?",
                                                ["d", "s", "q"],
                                            )
                                            if delete_entry_audio_file == "y":
                                                audio_file_path = os.path.join(
                                                    cue_dir.dir, audio_file
                                                )
                                                send2trash(audio_file_path)
                                                print(
                                                    "Successfully deleted audio source "
                                                    f"file: {audio_file}"
                                                )
                                    else:
                                        send2trash(cue_audio_file_path)
                                        print(
                                            "Successfully deleted audio source file: "
                                            f"{cue_audio_file}"
                                        )
                                        send2trash(cue_path)
                                        print(
                                            f"Successfully deleted cue file: {cue_file}"
                                        )
                                elif cue_decision == "q":
                                    print("Quit")
                                    sys.exit(0)
                                else:
                                    print(f"Skipped '{cue_file}'")
                                    continue
                            else:
                                print(
                                    f"Flacon had some issues with '{cue_path}': {std}"
                                )
                        elif cue_decision == "q":
                            print("Quit")
                            sys.exit(0)
                        else:
                            print(f"Skipped '{cue_path}'")
                            continue

                print("Let's now deal with directories with single cue file")

                cues_to_split = []
                cues_to_delete = []
                min_audio_files = 1
                for cue_dir in single_cue:
                    cue_file = cue_dir.cues[0]
                    cue_path = os.path.join(cue_dir.dir, cue_file)
                    cue = CueParser(cue_path)
                    files_equal_tracks = len(cue_dir.audio_files) == len(cue.tracks)
                    more_files_than_min = len(cue_dir.audio_files) > min_audio_files
                    if files_equal_tracks and more_files_than_min:
                        cues_to_delete.append(cue_dir)
                    else:
                        cues_to_split.append(cue_dir)
                assert len(cues_to_delete) + len(cues_to_split) == len(single_cue)
                if cues_to_delete:
                    print(
                        f"Found {len(cues_to_delete)} cue files with more than "
                        f"{min_audio_files} track that looks to be already extracted"
                    )
                    for cue_dir in cues_to_delete:
                        cue_file = cue_dir.cues[0]
                        cue_path = os.path.join(cue_dir.dir, cue_file)
                        cue = CueParser(cue_path)
                        print(
                            f"\n\nThere are {len(cue_dir.audio_files)} audio files in "
                            f"{cue_dir.dir}"
                        )
                        for f in sorted(cue_dir.audio_files):
                            print(f"* {f}")
                        print(
                            "CUE Titles:\n*",
                            "\n* ".join(
                                f"{t.get('TRACK_NUM')} - {t.get('TITLE', 'NO TITLE ENTRY')}"
                                for t in sorted(
                                    cue.tracks, key=lambda t: t["TRACK_NUM"]
                                )
                            ),
                        )
                    delete_extracted_cues = prompt(
                        f"Delete '{len(cues_to_delete)}' already extracted CUE files?",
                        ["d", "s", "q"],
                    )
                    if delete_extracted_cues in ["d", "y"]:
                        for cue_dir in cues_to_delete:
                            cue_file = cue_dir.cues[0]
                            cue_path = os.path.join(cue_dir.dir, cue_file)
                            send2trash(cue_path)
                        print(f"Deleted {len(cues_to_delete)} extracted CUE files")
                    elif delete_extracted_cues == "q":
                        print("Quit")
                        sys.exit(0)
                    else:
                        print(f"Skipped '{cue_file}'")

                if cues_to_split:
                    for cue_dir in cues_to_split:
                        cue_file = cue_dir.cues[0]
                        cue_path = os.path.join(cue_dir.dir, cue_file)
                        cue = CueParser(cue_path)
                        if not cue_dir.audio_files:
                            print(f"Found cue file without audio files: {cue_dir}")
                        else:
                            print(
                                f"\n\nOnly {len(cue_dir.audio_files)} audio file "
                                f"'{cue_dir.audio_files[0]}' in '{cue_dir.dir}'"
                            )
                            print(
                                f"Looks like it should be split into {len(cue.tracks)} tracks "
                                f"defined in '{cue_file}':"
                            )
                            print(
                                "CUE Tracks:\n*",
                                "\n* ".join(
                                    f"{t.get('TRACK_NUM')} - {t.get('TITLE', 'NO TITLE ENTRY')}"
                                    for t in sorted(
                                        cue.tracks, key=lambda t: t["TRACK_NUM"]
                                    )
                                ),
                            )

                    cue_decision = prompt(
                        "Would you like to split those cue files with Flacon and delete them afterwards?",
                        ["p", "s", "q"],
                    )

                    if cue_decision == "p":
                        for cue_dir in cues_to_split:
                            cue_file = cue_dir.cues[0]
                            cue_path = os.path.join(cue_dir.dir, cue_file)
                            cue = CueParser(cue_path)
                            cmd = f"flacon -s {shlex.quote(cue_path)}"
                            print(cmd)
                            return_code, std = self._process_command(cmd)
                            if return_code == 0:
                                print(f"Flacon successfully processed '{cue_path}'")
                                cue_audio_file = (
                                    cue.meta.get("FILE").replace(" ", "_").lower()
                                )
                                cue_audio_file_path = os.path.join(
                                    cue_dir.dir, cue_audio_file
                                )
                                if os.path.exists(cue_audio_file_path):
                                    send2trash(cue_audio_file_path)
                                    print(
                                        f"Successfully deleted audio source file: {cue_audio_file}"
                                    )
                                    send2trash(cue_path)
                                    print(f"Successfully deleted cue file: {cue_file}")
                                else:
                                    print(
                                        f"Couldn't find audio file '{cue_audio_file}' specified in '{cue_file}'"
                                    )
                                    for audio_file in cue_dir.audio_files:
                                        audio_file_path = os.path.join(
                                            cue_dir.dir, audio_file
                                        )
                                        send2trash(audio_file_path)
                                        print(
                                            f"Successfully deleted audio source file: {audio_file}"
                                        )
                                        send2trash(cue_path)
                                        print(
                                            f"Successfully deleted cue file: {cue_file}"
                                        )
                            else:
                                print(
                                    f"Flacon had some issues with '{cue_path}': {std}"
                                )
                    elif cue_decision == "q":
                        print("Quit")
                        sys.exit(0)
                    else:
                        print(f"Skipped '{cue_path}'")

                print("Cleaned up all directories with cue files")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped cleaning up directories with cue files")

    def _process_command(
        self, command: str, *, stdout=None
    ) -> tuple[int, tuple[bytes, bytes] | None]:
        """Executes shell command with subprocess.Popen.
        Returns tuple, where first element is a process return code,
        and the second is a tuple of stdout and stderr output.
        """
        print(f"Executing shell command: {command}")
        prc = Popen(command, shell=True, stdout=stdout, executable="/bin/bash")
        std = prc.communicate()
        return prc.returncode, std


class CleanUpJpgAlbumArtFileNamesPlugin(TeebPlugin):
    """Plugin to clean up JPG album art filenames."""

    def get_name(self) -> str:
        return "clean_up_jpg_album_art_file_names"

    def get_description(self) -> str:
        return "Clean up JPG album art filenames according to naming conventions"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        filepaths = find.album_art_files(directory)
        if not filepaths:
            print(f"No jpg album art files found to clean-up in: {directory}")
        else:
            print(
                f"Found {len(filepaths)} suggestions for changing jpg album art file names"
            )
            decision = prompt(
                "Proceed with album art file name change suggestions?", ["y", "n", "q"]
            )
            if decision == "y":
                import teeb.suggest

                for sub_dir, _, files in os.walk(directory):
                    album_art_files = []
                    for file in files:
                        extension = Path(file).suffix[1:]
                        filename = Path(file).name
                        if extension in ["jpg", "png"]:
                            suggestions = teeb.suggest.new_art_file_name(filename)
                            if suggestions:
                                album_art_files.append((file, suggestions))
                    if album_art_files:
                        print(f"\n\nSuggestions for album art in: {sub_dir}")
                        for filename, suggestions in album_art_files:
                            if len(suggestions) == 1:
                                print(f"    {filename} -> {suggestions[0]}")
                            else:
                                txt_suggestions = "; ".join(
                                    f"({idx + 1}): {sug}"
                                    for idx, sug in enumerate(suggestions)
                                )
                                print(f"    {filename} -> {txt_suggestions}")

                        decision = prompt(
                            "Apply suggested file name changes?", ["y", "n", "s", "q"]
                        )

                        if decision == "y":
                            for filename, suggestions in album_art_files:
                                if len(suggestions) > 1:
                                    options = ["n", "s", "q"]
                                    options.extend(
                                        [str(n) for n in range(1, len(suggestions) + 1)]
                                    )
                                    num = prompt(
                                        f"Choose suggestion for {filename}?", options
                                    )
                                    if num not in ["n", "q"]:
                                        num = int(num) - 1
                                        suggestion = suggestions[num]
                                    elif num == "n":
                                        continue
                                    elif num == "s":
                                        return
                                    else:
                                        sys.exit(0)
                                else:
                                    suggestion = suggestions[0]
                                old_path = os.path.join(sub_dir, filename)
                                new_path = os.path.join(sub_dir, suggestion)
                                if os.path.exists(new_path):
                                    print(f"File already exists: {new_path}")
                                else:
                                    try:
                                        os.rename(old_path, new_path)
                                    except OSError as err:
                                        print(err)
                        elif decision == "q":
                            print("Quit")
                            sys.exit(0)
                        elif decision == "s":
                            print("Skip this step")
                            return
                        else:
                            continue
                print("Cleaned up all jpg album art file names")
            elif decision == "q":
                print("Quit")
                sys.exit(0)
            else:
                print("Skipped cleaning up jpg album art file names")


class DeleteEmptyDirectoriesPlugin(TeebPlugin):
    """Plugin to delete empty directories."""

    def get_name(self) -> str:
        return "delete_empty_directories"

    def get_description(self) -> str:
        return "Delete empty directories"

    def execute(self, directory: str, config: dict[str, Any]) -> None:
        empty = find.empty_directories(directory)
        if empty:
            print(f"Found {len(empty)} empty directories.")
            print("\n".join(empty))
            decision = prompt("Delete all empty directories?", ["y", "n", "s", "q"])
            if decision == "y":
                for sub_dir in empty:
                    try:
                        send2trash(sub_dir)
                        print(f"Moved '{sub_dir}' to trashbin")
                    except OSError as err:
                        print(err)
            elif decision == "s":
                print("Skip this step")
                return
            elif decision == "q":
                print("Quit")
                sys.exit(0)
        else:
            print("No empty directories found")
