Simple test job for GitLab (analyse `testScript.sh`):

```yaml
test:
    image: koalaman/shellcheck-alpine:latest
    stage: test
    script: 
    - shellcheck testScript.sh
```

Here is a CI job that will lint all shell-scripts in a Git repository:

```yaml
test:
    image: koalaman/shellcheck-alpine:latest
    stage: test
    before_script:
    - apk update
    - apk add git
    script:
    - git ls-files --exclude='*.sh' --ignored -c -z | xargs -0r shellcheck
```
