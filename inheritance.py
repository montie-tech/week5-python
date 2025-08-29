# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

    def power_on(self):
        return f"{self.device_info()} is now ON."

    def power_off(self):
        return f"{self.device_info()} is now OFF."


# Child Class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)   # Inherit attributes from Device
        self.os = os
        self.storage = storage
        self.apps = []  # empty list to store apps

    def install_app(self, app_name):
        self.apps.append(app_name)
        return f"{app_name} installed successfully on {self.device_info()}."

    def list_apps(self):
        return f"Installed apps: {', '.join(self.apps)}" if self.apps else "No apps installed."

    def device_info(self):
        # Polymorphism: overriding the parent method
        return f"{self.brand} {self.model} running {self.os} with {self.storage}GB storage."


# Another Child Class (e.g., Tablet)
class Tablet(Device):
    def __init__(self, brand, model, screen_size):
        super().__init__(brand, model)
        self.screen_size = screen_size

    def device_info(self):
        return f"{self.brand} {self.model} with {self.screen_size}-inch display."


# --- Example Usage ---
phone1 = Smartphone("Samsung", "Galaxy S23", "Android", 256)
print(phone1.power_on())
print(phone1.install_app("WhatsApp"))
print(phone1.install_app("Spotify"))
print(phone1.list_apps())
print(phone1.device_info())
print(phone1.power_off())

print("\n")

tablet1 = Tablet("Apple", "iPad Pro", 12.9)
print(tablet1.power_on())
print(tablet1.device_info())
print(tablet1.power_off())
