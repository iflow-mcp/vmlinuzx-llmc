from setuptools import setup, find_packages, find_namespace_packages

# Find regular packages
packages = find_packages(exclude=["tests*", "tests.*", "DOCS*", "scripts*", "benchmarks*", ".agent*", ".sisyphus*", "config*", "dist*", "metrics*", ".git*"])

# Find namespace packages (like llmc which has no __init__.py)
namespace_packages = find_namespace_packages(exclude=["tests*", "tests.*", "DOCS*", "scripts*", "benchmarks*", ".agent*", ".sisyphus*", "config*", "dist*", "metrics*", ".git*"])

# Combine both
all_packages = list(set(packages + namespace_packages))

setup(
    packages=all_packages,
)