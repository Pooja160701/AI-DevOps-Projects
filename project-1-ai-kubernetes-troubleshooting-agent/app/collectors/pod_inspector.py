from kubernetes import client, config

print("LOADING KUBECONFIG")
config.load_kube_config()

print("CREATING CLIENT")
v1 = client.CoreV1Api()


def get_pods():

    print("CALLING KUBERNETES API")
    pods = v1.list_pod_for_all_namespaces()

    print("RESPONSE RECEIVED")
    results = []

    for pod in pods.items:

        status = pod.status.phase
        reason = None

        if pod.status.container_statuses:

            for container in pod.status.container_statuses:

                if container.state.waiting:
                    reason = container.state.waiting.reason

                elif container.state.terminated:
                    reason = container.state.terminated.reason

        results.append(
            {
                "name": pod.metadata.name,
                "namespace": pod.metadata.namespace,
                "phase": status,
                "reason": reason,
            }
        )

    return results


if __name__ == "__main__":
    from pprint import pprint
    pprint(get_pods())