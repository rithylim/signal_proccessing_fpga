# 2026-12-08T09:41:29.885544100
import vitis

client = vitis.create_client()
client.set_workspace(path="hls")

comp = client.create_hls_component(name = "fir_filter",cfg_file = ["hls_config.cfg"],template = "empty_hls_component")

cfg = client.get_config_file(path="C:\Users\rithy\Desktop\N7-ESECA\SignalProcessing\pre_lab\hls\fir_filter\hls_config.cfg")

cfg.set_values(key="syn.file", values=["../../hls_src/src/filters.h", "../../hls_src/src/fir_filter.cpp", "../../hls_src/src/iir_filter.cpp"])

cfg.set_values(key="syn.blackbox.file", values=[])

cfg.set_values(key="syn.file", values=["../../hls_src/src/filters.h", "../../hls_src/src/fir_filter.cpp"])

cfg.set_values(key="syn.blackbox.file", values=[])

comp = client.get_component(name="fir_filter")
comp.run(operation="C_SIMULATION")

vitis.dispose()

