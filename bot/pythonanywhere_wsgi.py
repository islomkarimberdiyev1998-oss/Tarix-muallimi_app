# PythonAnywhere WSGI fayli uchun namuna.
# Web bo'limidagi "WSGI configuration file" ichidagi BARCHA matnni o'chirib, shuni qo'ying
# va ikki qatorni o'zingiznikiga almashtiring.
import os
import sys

os.environ["BOT_TOKEN"] = "BU_YERGA_BOT_TOKENI"        # @BotFather bergan token
os.environ["ADMIN_IDS"] = "BU_YERGA_TELEGRAM_ID"       # @userinfobot ko'rsatgan raqam
os.environ["DB_PATH"] = "/home/islomkarimberdiyev/results.db"

sys.path.insert(0, "/home/islomkarimberdiyev")
from server import application  # noqa: E402,F401
