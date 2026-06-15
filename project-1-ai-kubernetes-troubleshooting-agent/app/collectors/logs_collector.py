from kubernetes import client, config

config.load_kube_config()

v1 = client.CoreV1Api()


def get_logs(pod_name, namespace="default"):

    try:

        logs = v1.read_namespaced_pod_log(
            name=pod_name,
            namespace=namespace,
            tail_lines=50,
        )

        return logs

    except Exception as e:
        return str(e)


if __name__ == "__main__":

    pod_name = "broken-app-b949487c8-ntlgs"

    print(get_logs(pod_name))