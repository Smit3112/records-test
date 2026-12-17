#!/usr/bin/env python

import os
import sys
from shutil import rmtree

from setuptools import Command, setup

here = os.path.abspath(os.path.dirname(__file__))


class PublishCommand(Command):
    """Support setup.py publish."""

    description = "Build and publish the package."
    user_options = []

    @staticmethod
    def status(s):
        """Prints things in bold."""
        print("\033[1m{}\033[0m".format(s))

    def initialize_options(self):
        pass

    def finalize_options(self):
        pass

    def run(self):
        try:
            self.status("Removing previous builds...")
            rmtree(os.path.join(here, "dist"))
        except FileNotFoundError:
            pass

        self.status("Building Source and Wheel distribution...")
        os.system("{} setup.py sdist bdist_wheel".format(sys.executable))

        self.status("Uploading the package to PyPi via Twine...")
        os.system("twine upload dist/*")

        raise SystemExit()


requires = [
    "SQLAlchemy>=2.0",
    "tablib>=0.11.4",
    "openpyxl>2.6.0",  # https://github.com/kennethreitz-archive/records/pull/184#issuecomment-606207851
    "docopt",
]
version = "0.6.0"


def read(f):
    with open(os.path.join(here, f), encoding="utf-8") as fh:
        return fh.read()


setup(
    name="records",
    version=version,
    description="SQL for Humans",
    long_description=read("README.rst") + "\n\n" + read("HISTORY.rst"),
    author="Kenneth Reitz",
    author_email="me@kennethreitz.org",
    url="https://github.com/kennethreitz/records",
    py_modules=["records"],
    package_data={"": ["LICENSE"]},
    include_package_data=True,
    entry_points={
        "console_scripts": ["records=records:cli"],
    },
    install_requires=requires,
    extras_require={
        "pandas": ["tablib[pandas]"],
        "pg": ["psycopg2-binary"],
        "redshift": ["sqlalchemy-redshift", "psycopg2"],
        # TODO: Add the rest.
    },
    license="ISC",
    zip_safe=False,
    python_requires=">=3.9",
    classifiers=(
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Natural Language :: English",
        "License :: OSI Approved :: ISC License (ISCL)",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: Implementation :: CPython",
    ),
    cmdclass={
        "publish": PublishCommand,
    },
)