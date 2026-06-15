from kubernetes import client
from app.config import get_client


def get_endpoints():

    v1 = get_client()

    endpoints = []

    for ep in v1.list_endpoints_for_all_namespaces().items:

        has_endpoints = False

        if ep.subsets:
            has_endpoints = True

        endpoints.append(
            {
                "name": ep.metadata.name,
                "namespace": ep.metadata.namespace,
                "has_endpoints": has_endpoints,
            }
        )

    return endpoints