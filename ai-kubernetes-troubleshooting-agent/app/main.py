from graph.workflow import graph
from pprint import pprint
from app.database.crud import save_investigation


def main():

    result = graph.invoke({})

    save_investigation(
        pod_name=result["pod_name"],
        root_cause=result["root_cause"],
        confidence=result["confidence"],
        recommendation=result["recommendation"],
        prevention=result["prevention"],
    )

    print("\n=== AI KUBERNETES INCIDENT REPORT ===\n")

    print(f"Pod: {result['pod_name']}")

    print(f"\nRoot Cause:")
    print(result["root_cause"])

    print(f"\nConfidence:")
    print(result["confidence"])

    print(f"\nRecommendation:")
    print(result["recommendation"])

    print(f"\nPrevention:")
    print(result["prevention"])

    try:
        save_investigation(
            pod_name=result["pod_name"],
            root_cause=result["root_cause"],
            confidence=result["confidence"],
            recommendation=result["recommendation"],
            prevention=result["prevention"],
        )
    except Exception as e:
        print(f"Database save failed: {e}")

if __name__ == "__main__":
    main()