Simple test job for GitLab (analyse testScript.sh):

```yaml
test:
    image: koalaman/shellcheck-alpine:latest
    stage: test
    script: 
    - shellcheck testScript.sh
```