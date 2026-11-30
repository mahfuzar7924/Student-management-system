from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentManagementTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            name="Alex Johnson",
            email="alex@example.com",
            age=20,
            department="Computer Science",
        )

    def test_student_list_displays_students(self):
        response = self.client.get(reverse("student_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alex Johnson")
        self.assertContains(response, "alex@example.com")

    def test_student_can_be_created(self):
        response = self.client.post(
            reverse("student_create"),
            {
                "name": "Sam Lee",
                "email": "sam@example.com",
                "age": 21,
                "department": "Mathematics",
            },
        )

        self.assertRedirects(response, reverse("student_list"))
        self.assertTrue(Student.objects.filter(email="sam@example.com").exists())

    def test_invalid_email_is_rejected(self):
        response = self.client.post(
            reverse("student_create"),
            {
                "name": "Sam Lee",
                "email": "not-an-email",
                "age": 21,
                "department": "Mathematics",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Student.objects.filter(name="Sam Lee").exists())

    def test_student_can_be_updated(self):
        response = self.client.post(
            reverse("student_update", args=[self.student.pk]),
            {
                "name": "Alex Smith",
                "email": "alex@example.com",
                "age": 22,
                "department": "Physics",
            },
        )

        self.assertRedirects(response, reverse("student_list"))
        self.student.refresh_from_db()
        self.assertEqual(self.student.name, "Alex Smith")
        self.assertEqual(self.student.age, 22)
        self.assertEqual(self.student.department, "Physics")

    def test_student_delete_requires_post(self):
        response = self.client.get(
            reverse("student_delete", args=[self.student.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Student.objects.filter(pk=self.student.pk).exists())

        response = self.client.post(
            reverse("student_delete", args=[self.student.pk])
        )

        self.assertRedirects(response, reverse("student_list"))
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())
