kubectl apply -f kubernetes/crashloopbackoff/
kubectl apply -f kubernetes/pendingpod/
kubectl apply -f kubernetes/imagepullbackoff/
kubectl apply -f kubernetes/oomkilled/
kubectl apply -f kubernetes/service-mismatch/
kubectl apply -f kubernetes/dns-failure/
kubectl apply -f kubernetes/readiness-failure/
kubectl apply -f kubernetes/rollout-failure/