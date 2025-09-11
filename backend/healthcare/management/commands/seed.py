from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from healthcare.models import Doctor, Patient, PatientDoctorMapping
from faker import Faker
import random

User = get_user_model()
fake = Faker()

class Command(BaseCommand):
    help = 'Seed the DB with sample users, doctors, patients, and mappings'

    def handle(self, *args, **options):
        # Create users
        users = []
        for _ in range(5):
            email = fake.unique.email()
            user = User.objects.create_user(
                username=email,
                email=email,
                name=fake.name(),
                password='TestPass123'
            )
            users.append(user)
        self.stdout.write(self.style.SUCCESS('Created 5 users'))

        # Create doctors
        specs = ['CARDIOLOGY', 'NEUROLOGY', 'ORTHOPEDICS', 'PEDIATRICS', 'GENERAL']
        doctors = []
        for _ in range(10):
            doc = Doctor.objects.create(
                name=fake.name(),
                email=fake.unique.email(),
                phone=fake.phone_number()[:15],
                specialization=random.choice(specs),
                qualification=fake.job()[:200],
                experience_years=random.randint(1, 30),
                consultation_fee=round(random.uniform(50, 300), 2)
            )
            doctors.append(doc)
        self.stdout.write(self.style.SUCCESS('Created 10 doctors'))

        # Create patients
        patients = []
        for _ in range(20):
            pat = Patient.objects.create(
                name=fake.name(),
                email=fake.unique.email(),
                phone=fake.phone_number()[:15],
                address=fake.address()[:1000],
                date_of_birth=fake.date_of_birth(minimum_age=1, maximum_age=90),
                gender=random.choice(['M', 'F', 'O']),
                medical_history=fake.text(max_nb_chars=200),
                created_by=random.choice(users)
            )
            patients.append(pat)
        self.stdout.write(self.style.SUCCESS('Created 20 patients'))

        # Create patient–doctor mappings
        count = 0
        for _ in range(30):
            patient = random.choice(patients)
            doctor = random.choice(doctors)
            if not PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
                PatientDoctorMapping.objects.create(
                    patient=patient,
                    doctor=doctor,
                    notes=fake.sentence()[:200],
                    is_active=bool(random.getrandbits(1))
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f'Created {count} mappings'))
