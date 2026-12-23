"""Prints the version of the build info action."""
from _version import get_keywords

print("::notice title=build info::version " + get_keywords()["refnames"].strip())
