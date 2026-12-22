import usb_cdc
import supervisor

supervisor.set_usb_identification(
    product="Serial Wombat I2C Bridge"
)
# Keep the normal CircuitPython console and also create a separate
# USB CDC data port for the Serial Wombat bridge.
usb_cdc.set_names(
    data_control_interface_name="Serial Wombat I2C Bridge"
)

usb_cdc.enable(console=True, data=True)
