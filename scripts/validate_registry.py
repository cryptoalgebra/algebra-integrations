"""Validate contract addresses and pool init code hashes in the DEX registry."""

import json
import re
import sys
from pathlib import Path

from Crypto.Hash import keccak

DATA = Path(__file__).resolve().parent.parent / "algebra-dexes.json"
ADDRESS = re.compile(r"0x[0-9a-fA-F]{40}")
INIT_CODE_HASH = re.compile(r"0x[0-9a-fA-F]{64}")


def reject_duplicate_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate JSON key: {key}")
        obj[key] = value
    return obj


def validate_address(value, field):
    if not isinstance(value, str) or not ADDRESS.fullmatch(value):
        raise ValueError(f"{field}: expected a 20-byte hex address, got {value!r}")

    address = value[2:].lower()
    digest = keccak.new(digest_bits=256, data=address.encode("ascii")).hexdigest()
    expected = "0x" + "".join(
        char.upper() if int(nibble, 16) >= 8 else char
        for char, nibble in zip(address, digest)
    )
    if value != expected:
        raise ValueError(f"{field}: invalid EIP-55 checksum, expected {expected}")


def validate_deployment(deployment):
    init_code_hash = deployment.get("initCodeHash")
    if not isinstance(init_code_hash, str) or not INIT_CODE_HASH.fullmatch(init_code_hash):
        raise ValueError(f"initCodeHash: expected a 32-byte hex hash, got {init_code_hash!r}")

    addresses = deployment.get("addresses")
    if not isinstance(addresses, dict):
        raise ValueError("addresses: expected an object")

    for key in ("factory", "poolDeployer", "swapRouter", "quoter"):
        validate_address(addresses.get(key), f"addresses.{key}")

    quoter_v2 = addresses.get("quoterV2")
    if quoter_v2 is not None:
        validate_address(quoter_v2, "addresses.quoterV2")

    custom_deployers = addresses.get("customPoolDeployers")
    if custom_deployers is not None:
        if not isinstance(custom_deployers, list):
            raise ValueError("addresses.customPoolDeployers: expected an array or null")
        for index, address in enumerate(custom_deployers):
            validate_address(address, f"addresses.customPoolDeployers[{index}]")


def main():
    try:
        deployments = json.loads(
            DATA.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys
        )
    except ValueError as error:
        sys.exit(f"{DATA.name}: {error}")
    for deployment in deployments:
        try:
            validate_deployment(deployment)
        except ValueError as error:
            sys.exit(f"{deployment['name']} ({deployment['network']}): {error}")
    print(f"Validated registry ({len(deployments)} deployments)")


if __name__ == "__main__":
    main()
