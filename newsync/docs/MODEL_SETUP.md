# Model Setup (t5-small on CPU)

- pip install transformers torch
- Ensure HF_DEVICE=cpu in .env
- First run will download the model (~230MB).
- If laptop is slow, set HF_MODEL=sshleifer/tiny-t5 for development.
