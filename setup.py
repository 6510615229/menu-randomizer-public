from setuptools import setup, find_packages

setup(
    name="meal_app",
    version="1.0",
    packages=find_packages(),
    py_modules=["cli"],  # เพิ่ม cli.py ให้ setup.py รู้จัก
    install_requires=[
        "requests",
    ],
    entry_points={
        "console_scripts": [
            "app=cli:main",  # ชี้ไปที่ฟังก์ชัน main ใน cli.py
        ],
    },
)
