## Ignoring errors

To ignore a shellcheck error, you can do one of three things:

### Ignoring one specific instance in a file

Use a [[directive]] to disable a certain instance:

    hexToAscii() {
      # shellcheck disable=SC2059
      printf "\x$1"
    }

### Ignoring errors in one specific run

Use a `-e` flag to disable a specific error when running shellcheck:

    $ shellcheck -e SC2059 myscript

### Ignoring one or more type of error forever

Set the `SHELLCHECK_OPTS` variable in your `.bashrc`, `/etc/profile` or equivalent:

    export SHELLCHECK_OPTS="-e SC2059 -e SC2034 -e SC1090"

### Ignoring all instances in a file (0.4.4+)
Add a [[directive]] at the top of the file:

    #!/bin/sh
    # shellcheck disable=SC2059

Note that the [[directive]] must be on the first line after the shebang ([#779](https://github.com/koalaman/shellcheck/issues/779)). That will be fixed in 0.4.6+