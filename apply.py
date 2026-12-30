"""Apply the bundled Project Metal Saga release candidate with Python 3."""
import argparse
import hashlib
from pathlib import Path
import zlib

def checked(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise SystemExit(f"Unexpected file: {path} (CRC32 {zlib.crc32(data):08X}). Check README.md.")
    return data

def decode(source, patch):
    cursor = 4
    def number():
        nonlocal cursor
        value, weight = 0, 1
        while True:
            byte = patch[cursor]
            cursor += 1
            value += weight * (byte & 127)
            if byte & 128:
                return value
            weight *= 128
            value += weight

    source_size, target_size, metadata = number(), number(), number()
    cursor += metadata
    if len(source) != source_size:
        raise SystemExit("Incorrect source length")
    output = bytearray()
    relative = 0
    while cursor < len(patch) - 12:
        code = number()
        length, mode = 1 + (code >> 2), code & 3
        if mode == 0:
            output.extend(source[len(output):len(output)+length])
        elif mode == 1:
            output.extend(patch[cursor:cursor+length])
            cursor += length
        elif mode == 2:
            offset = number()
            relative += (offset >> 1) * (-1 if offset & 1 else 1)
            output.extend(source[relative:relative+length])
            relative += length
        else:
            raise SystemExit("Unsupported action for this release")
    if len(output) != target_size or hashlib.sha256(output).hexdigest() != '6a7d7d44907910884e41cbe11ee49adef75ab76b4f234dbc8a02820916406edb':
        raise SystemExit("Output verification failed")
    return output

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('original', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    patch = checked(Path(__file__).with_name('MetalSaga_EN_v1.0.0-rc6.bps'),
                    '9e547ce9d2ec560e4b71e592b82c988a31a7f03404b8bd4b7f23af14fc6a6875')
    src = checked(args.original, 'bb81592efc88b858eae956520ebff5676c792880d71b0d3e3ae8dc0f97fb329a')
    result = decode(src, patch)
    try:
        with args.output.open('xb') as dest:
            dest.write(result)
    except FileExistsError:
        raise SystemExit("Output already exists. Choose a new filename.")
    print(f"Verified {args.output} (CRC32 {zlib.crc32(result):08X})")
