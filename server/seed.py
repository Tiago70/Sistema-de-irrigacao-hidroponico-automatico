import models
from core.database import get_db
from security.password import hash

def seed():
    db = next(get_db())
    password = hash("admin123")
    user = models.Users(email="example@gmail.com", password=password)
    device = models.Devices(device_id="rasp_id")
    user.devices.append(device)
    db.add(user)

    try:
        db.commit()
    except Exception as e:
        db.rollback()
        print(f"Dados iniciais já adicionados")
    else:
        print('Dados iniciais adicionados no banco de dados')

seed()