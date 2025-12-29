# ComfyUI-daveand-utils

```
cd custom_nodes
git clone https://github.com/daveand/ComfyUI-daveand-utils.git
```

## Nodes
### ModelConfigSelector
This node saves a configuration for each checkpoint located in `models/checkpoints/` \
You can also enable manual override and also save the current manual values with `save_manual_values` enabled. \
\
<img height="500" alt="image" src="https://github.com/user-attachments/assets/a1ef78b4-6297-4a7f-9813-ae5bf945b6d7" />

Inputs\
`ckpt_name` - Select the checkpoint you want to load the configuration for.\
`manual_values` - Enable this if you want to use manual values. This bypasses all the values from the configuration file.\
`save_manual_values` - Enable this if you want to save the manual values to the current checkpoint configuration.\
`steps, cfg, sampler, scheduler, clipskip, bypass_clipskip` - Manual values effective only if `manual_values` is enabled\
\
Outputs\
