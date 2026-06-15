from kubernetes import client, config


def get_services():

    config.load_kube_config()

    v1 = client.CoreV1Api()

    services = []

    svc_list = v1.list_service_for_all_namespaces()

    for svc in svc_list.items:

        services.append(
            {
                "name": svc.metadata.name,
                "namespace": svc.metadata.namespace,
                "selector": svc.spec.selector,
            }
        )

    return services


def get_endpoints():

    config.load_kube_config()

    v1 = client.CoreV1Api()

    endpoints = []

    ep_list = v1.list_endpoints_for_all_namespaces()

    for ep in ep_list.items:

        endpoints.append(
            {
                "name": ep.metadata.name,
                "namespace": ep.metadata.namespace,
                "has_endpoints": bool(ep.subsets),
            }
        )

    return endpoints