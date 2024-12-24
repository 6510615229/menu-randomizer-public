from setuptools import setup, find_packages

setup(
    name="meal_app",
    version="1.0",
    packages=find_packages(),  # ถ้ามีหลายไฟล์ในแพ็คเกจ
    py_modules=["cli"],  # เพิ่ม cli.py ให้ setup.py รู้จัก
    install_requires=[
        "requests",  # ถ้าใช้ไลบรารีอื่นๆ เช่น requests หรือไลบรารีเพิ่มเติม
    ],
    entry_points={
        "console_scripts": [
            "app=cli:app",  # ชี้ไปที่ฟังก์ชัน 'app' ใน cli.py
        ],
    },
)
