For a basic configuration, place the following in your `.drone.yml`:

```yaml
---
kind: pipeline
type: docker
name: default

steps:
  - name: shellcheck
    image: koalaman/shellcheck-alpine:stable
    commands:
      - "shellcheck testScript.sh"
```

To check all `.sh` files in the repo:

```yaml
steps:
  - name: shellcheck
    image: koalaman/shellcheck-alpine:stable
    commands:
      - "find . -name *.sh -exec shellcheck {} +"
```
