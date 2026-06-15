from kubernetes import client, config

config.load_kube_config()

v1 = client.CoreV1Api()


def get_events(namespace="default"):

    events = v1.list_namespaced_event(namespace)

    results = []

    for event in events.items:

        results.append(
            {
                "reason": event.reason,
                "message": event.message,
                "type": event.type,
            }
        )

    return results


if __name__ == "__main__":

    from pprint import pprint

    pprint(get_events())