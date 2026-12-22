import usb_cdc
import supervisor

supervisor.set_usb_identification(
    product="Serial Wombat I2C Bridge"
)

usb_cdc.set_names(
    data_control_interface_name="Serial Wombat I2C Bridge"
)

usb_cdc.enable(
    console=False,
    data=True
)
