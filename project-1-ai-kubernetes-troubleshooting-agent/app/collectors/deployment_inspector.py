from kubernetes import client, config

config.load_kube_config()

apps_v1 = client.AppsV1Api()


def get_deployments():

    deployments = apps_v1.list_deployment_for_all_namespaces()

    results = []

    for dep in deployments.items:

        results.append(
            {
                "name": dep.metadata.name,
                "namespace": dep.metadata.namespace,
                "replicas": dep.status.replicas,
                "available": dep.status.available_replicas,
                "ready": dep.status.ready_replicas,
            }
        )

    return results


if __name__ == "__main__":
    from pprint import pprint
    pprint(get_deployments())