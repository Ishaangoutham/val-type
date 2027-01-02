# val-type

A lightweight Python CLI utility that checks a file's actual binary header (its magic bytes) and compares it against its file extension to flag mismatches, renamed files, or disguised payloads.

## Features (v1.0)
- **Magic Bytes Inspection:** Opens files in binary mode (`"rb"`) and reads the first 16 bytes to inspect the true file signature instead of trusting the filename extension.
- **Mismatch Detection:** Compares the detected header prefix against a dictionary of known signatures and flags files whose extension doesn't match.
- **Safe Directory Scanning:** Scans regular files in the current directory while automatically skipping dotfiles and the script itself.
- **Error Handling:** Catches unreadable files/errors gracefully without crashing the scan, and handles `Ctrl+C` (`KeyboardInterrupt`) for a clean exit.

## Supported Signatures
| File Type | Magic Bytes (Hex) | Valid Extensions |
| :--- | :--- | :--- |
| **PNG Image** | `89 50 4E 47 0D 0A 1A 0A` | `.png` |
| **Legacy Office (OLE2)** | `D0 CF 11 E0 A1 B1 1A E1` | `.doc`, `.xls`, `.ppt` |
| **ZIP / Office Open XML / OpenDocument** | `50 4B 03 04` | `.docx`, `.xlsx`, `.pptx`, `.odp`, `.ods`, `.odt`, `.zip` |
| **PDF Document** | `25 50 44 46` | `.pdf` |
| **JPEG Image** | `FF D8 FF` | `.jpg`, `.jpeg` |

## Requirements
- Python 3.x (no external packages needed — uses only `os`)

## Usage
1. Clone the repository and copy `val-type.py` into the folder you want to scan (or run it from that directory):
```bash
git clone https://github.com/Ishaangoutham/val-type.git
cd val-type
python val-type.py
```
1. Any file whose extension doesn't match its detected binary signature will be flagged along with the extensions its header actually corresponds to.

## Example Output
```
file: fake.pdf with extension .pdf does not match its signature
the signature of the file shows that it could be:
.png
```
## Roadmap
[x] Single-directory binary header scanning and extension mismatch flagging (v1.0)

[ ] Add more file signatures (ELF, EXE/PE, GIF, etc.)

[ ] Recursive folder scanning with os.walk

[ ] CLI arguments with argparse to pass a target file or folder path

## License
MIT