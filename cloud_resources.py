# Configurations

VCPU_RATE_PER_HOUR = 0.05
VRAM_RATE_PER_HOUR = 0.02

REGION_STORAGE_RATE_PER_GB = {
    "us-east": 0.02,
    "qr-east": 0.025,
    "eu-west": 0.030,
    "us-west": 0.03,
}

STORAGE_TYPE_RATE_PER_GB = {
    "ebs": 0.01,
    "s3": 0.004,
    "sfs": 0.002,
}


# Parent Class


class CloudResources:
    """
    Requirements:
        - rid: Resource ID
        - name: Name of the resource
    Actions:
        - Validate rid and name
        - Calculate monthly cost
    """

    def __init__(self, rid: str, name: str):
        if not rid.strip():
            raise ValueError("rid cannot be empty.")
        if not name.strip():
            raise ValueError("name cannot be empty.")

        self.rid = rid
        self.name = name

    def monthly_cost(self) -> float:
        raise NotImplementedError("Other classes must implement monthly_cost().")


# VM


class VirtualMachine(CloudResources):
    def __init__(
        self, rid: str, name: str, vcpus: int, ram_gb: float, hours_per_month: float
    ):
        super().__init__(rid, name)

        if vcpus <= 3:
            raise ValueError("vcpus must be greater than 3.")
        if ram_gb <= 0:
            raise ValueError("ram_gb must be greater than 0.")
        if hours_per_month < 0:
            raise ValueError("hours_per_month cannot be negative.")

        self.vcpus = vcpus
        self.ram_gb = ram_gb
        self.hours_per_month = hours_per_month

    def monthly_cost(self) -> float:
        hourly = (VCPU_RATE_PER_HOUR * self.vcpus) + (VRAM_RATE_PER_HOUR * self.ram_gb)
        return hourly * self.hours_per_month


# Storage


class StorageBucket(CloudResources):
    def __init__(self, rid: str, name: str, storage_type: str, gb: float, region: str):
        super().__init__(rid, name)

        if gb <= 0:
            raise ValueError("gb must be greater than 0.")

        if region not in REGION_STORAGE_RATE_PER_GB:
            raise ValueError(
                f"Unknown region {region}, choose from {list(REGION_STORAGE_RATE_PER_GB)}"
            )

        if storage_type not in STORAGE_TYPE_RATE_PER_GB:
            raise ValueError(
                f"Unknown storage type {storage_type}, choose from {list(STORAGE_TYPE_RATE_PER_GB)}"
            )

        self.gb = gb
        self.region = region
        self.storage_type = storage_type

    @staticmethod
    def current_resource_list():
        print(f"Available Regions: {list(REGION_STORAGE_RATE_PER_GB)}")
        print(f"Available Storage Types: {list(STORAGE_TYPE_RATE_PER_GB)}")

    def monthly_cost(self) -> float:
        rate = (
            REGION_STORAGE_RATE_PER_GB[self.region]
            + STORAGE_TYPE_RATE_PER_GB[self.storage_type]
        )
        return rate * self.gb
