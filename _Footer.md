This check is also problematic with namerefs in bash.

For ex:

function fn() {
   local -n result="$1"
   result="some result"
}

results in a warning that results in unused, when in fact the result is propagated outside of the function..