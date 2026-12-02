"""Print a concise comparison of cloud service and deployment models."""

SERVICE_MODELS = (
    ("IaaS", "Virtual machines, storage, and networking", "Operating system and applications"),
    ("PaaS", "Managed runtime, platform, and infrastructure", "Application code and data"),
    ("SaaS", "Complete application", "Configuration and usage"),
)

DEPLOYMENT_MODELS = (
    ("Public", "Shared provider infrastructure, logically isolated"),
    ("Private", "Dedicated to one organization"),
    ("Hybrid", "Connected private and public environments"),
    ("Community", "Shared by organizations with common requirements"),
)


def main() -> None:
    print("CLOUD SERVICE MODELS")
    print(f"{'Model':<10} {'Provider manages':<55} Customer mainly manages")
    for model, provider, customer in SERVICE_MODELS:
        print(f"{model:<10} {provider:<55} {customer}")

    print("\nCLOUD DEPLOYMENT MODELS")
    for model, description in DEPLOYMENT_MODELS:
        print(f"- {model}: {description}")

    print("\nExample: hosting a VM is IaaS; deploying code to a managed app runtime is PaaS.")


if __name__ == "__main__":
    main()
