from accounts import CloudAccount
from cloud_resources import StorageBucket, VirtualMachine


def main() -> None:
    acc = CloudAccount(owner="Noran", _id="002B")

    while True:
        print(
            "\n 1) Add VM \t 2) Add Storage \t 3) Total Cost \t 4) Remove \t 5) List \t 0) Exit"
        )
        choice = input("Choose: ").strip()

        if choice == "1":
            rid = input("rid: ")
            name = input("name: ")
            vcpus = int(input("vcpus: "))
            ram_gb = float(input("ram_gb: "))
            hours_per_month = float(input("hours_per_month (e.g., 100): "))
            acc.add_resource(
                VirtualMachine(
                    rid=rid,
                    name=name,
                    vcpus=vcpus,
                    ram_gb=ram_gb,
                    hours_per_month=hours_per_month,
                )
            )
            print("VM added.")

        elif choice == "2":
            StorageBucket.current_resource_list()

            rid = input("rid: ")
            name = input("name: ")
            gb = float(input("gb: "))
            region = input("region: ")
            storage_type = input("Storage type: ")

            acc.add_resource(
                StorageBucket(
                    rid=rid, name=name, storage_type=storage_type, gb=gb, region=region
                )
            )
            print("Storage added.")

        elif choice == "5":
            lines = acc.list_resources()
            if not lines:
                print("No resources")
            else:
                print(lines)

        elif choice == "0":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
