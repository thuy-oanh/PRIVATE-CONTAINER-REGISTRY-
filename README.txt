BO SOURCE MAU - Private Container Registry (De tai 24)

vm1-registry/   Chep len VM1 vao /opt/registry (docker-compose.yml, nginx/conf.d/registry.conf)
                Can tu tao them: nginx/certs (registry.crt, registry.key), nginx/auth (htpasswd_all, htpasswd_push)
                Cac lenh tao nam o Buoc 3 trong bao cao Word.
app/            Ung dung Flask mau + Dockerfile + .gitlab-ci.yml. Day len project GitLab "flask-app".

Bien CI can khai bao tren GitLab: REGISTRY_HOST, REGISTRY_USER, REGISTRY_PASSWORD (Masked).
Tag cua runner: lab-vm2.
