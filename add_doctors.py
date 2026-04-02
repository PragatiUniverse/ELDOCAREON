import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'careon.settings')
django.setup()

from appointments.models import Doctor

def add_doctors():
    doctors = [
        {'name': 'Pragati', 'specialization': 'Cardiology'},
        {'name': 'Shweta', 'specialization': 'Cardiology'},
    ]
    
    for doctor_data in doctors:
        try:
            doctor, created = Doctor.objects.get_or_create(
                name=doctor_data['name'],
                defaults={'specialization': doctor_data['specialization']}
            )
            if created:
                print(f"Doctor '{doctor.name}' created successfully.")
            else:
                print(f"Doctor '{doctor.name}' already exists.")
        except Exception as e:
            print(f"Error adding doctor {doctor_data['name']}: {e}")

if __name__ == "__main__":
    add_doctors()
