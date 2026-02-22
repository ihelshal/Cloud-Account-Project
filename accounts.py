from cloud_resources import CloudResources

USERS_ID_LIST = {"Abdallah": "001A", "Noran": "002B", "Syed": "003C"}


class CloudAccount:
    def __init__(self, owner: str, _id: str, resources: list | None = None):
        if not owner.strip():
            raise ValueError("Owner cannot be empty.")

        if owner in USERS_ID_LIST:
            if USERS_ID_LIST[owner] == _id:
                print("Authentication success.")
            else:
                raise ValueError(f"{owner} provided an incorrect ID.")
        else:
            raise ValueError(f"{owner} does not exist in USERS_ID_LIST.")

        self.owner = owner
        self.resources = list(resources) if resources is not None else []

    def add_resource(self, resource: CloudResources) -> None:
        if any(r.rid == resource.rid for r in self.resources):
            raise ValueError(f"Resource with rid {resource.rid} already exists.")
        self.resources.append(resource)

    def remove_resource(self, rid: str) -> bool:
        for i, r in enumerate(self.resources):
            if r.rid == rid:
                self.resources.pop(i)
                return True
        return False

    def total_monthly_cost(self) -> float:
        return sum(r.monthly_cost() for r in self.resources)

    def list_resources(self):
        lines = []
        for r in self.resources:
            lines.append(f"{r.rid} | {r.name} | ${r.monthly_cost():.2f}")
        return lines
