For a basic configuration, place the following in your ` .drone.yml`:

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