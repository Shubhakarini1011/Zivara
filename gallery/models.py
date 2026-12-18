
from django.db import models
from django.conf import settings
from django.contrib.auth.models import User


# ==============================
# HOME PAGE
# ==============================

class HomePage(models.Model):
    logo = models.ImageField(upload_to='homepage/')
    banner_image = models.ImageField(upload_to='homepage/')
    intro_image = models.ImageField(upload_to='homepage/')

    intro_text = models.TextField()
    intro_heading = models.CharField(max_length=200)

    footer_text = models.CharField(
        max_length=200,
        default='@2026 ZIVARA'
    )

    def __str__(self):
        return "ZIVARA Home Page"


# ==============================
# SERVICES
# ==============================

class Service(models.Model):
    service_name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='services/')

    def __str__(self):
        return self.service_name


# ==============================
# MYZIVARA GALLERY
# ==============================

class Myzivara(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="Myzivara/")

    def __str__(self):
        return self.name


# ==============================
# MEHANDI DESIGNS
# ==============================

class MehandiDesign(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='mehndi/')
    code = models.IntegerField()
    price = models.IntegerField()

    def __str__(self):
        return self.name


# ==============================
# BOOKING SERVICES
# ==============================

class BookingService(models.Model):
    service_name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='booking_images/')

    def __str__(self):
        return self.service_name


# ==============================
# BEAUTICIAN IMAGES
# ==============================

class BeauticianImage(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='beautician/')
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title


# ==============================
# MEHANDI BOOKING
# ==============================

class MehandiBooking(models.Model):
    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    design = models.ForeignKey(
        MehandiDesign,
        on_delete=models.CASCADE
    )

    number_of_hands = models.IntegerField()
    total_amount = models.IntegerField()

    booking_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name


# ==============================
# MEHANDI ORDER
# ==============================

class MehandiOrder(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    booking_date = models.DateField()

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=30,
        default="Cash on Delivery"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name


# ==============================
# MEHANDI ORDER ITEMS
# ==============================

class MehandiOrderItem(models.Model):

    order = models.ForeignKey(
        MehandiOrder,
        on_delete=models.CASCADE,
        related_name="items"
    )

    design = models.ForeignKey(
        MehandiDesign,
        on_delete=models.PROTECT
    )

    number_of_hands = models.PositiveIntegerField()

    price_per_hand = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.design.name


# ==============================
# ARTIST APPLICATION
# ==============================

class ArtistApplication(models.Model):

    SPECIALIZATION_CHOICES = [
        ('Mehandi Artist', 'Mehandi Artist'),
        ('Makeup Artist', 'Makeup Artist'),
        ('Beautician', 'Beautician'),
        ('Hair Stylist', 'Hair Stylist'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Shortlisted', 'Shortlisted'),
        ('Rejected', 'Rejected'),
    ]

    # User details
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    artist_name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    address = models.TextField()

    specialization = models.CharField(
        max_length=50,
        choices=SPECIALIZATION_CHOICES
    )

    experience = models.CharField(max_length=100)

    # Document uploads
    resume = models.FileField(
        upload_to='artist_resumes/'
    )

    certificate = models.FileField(
        upload_to='artist_certificates/'
    )

    work_sample = models.ImageField(
        upload_to='artist_samples/',
        blank=True,
        null=True
    )

    # User preferred interview schedule
    preferred_interview_date = models.DateField(
        blank=True,
        null=True
    )

    preferred_interview_time = models.TimeField(
        blank=True,
        null=True
    )

    # Admin application status
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    # Admin confirmed interview schedule
    interview_date = models.DateField(
        blank=True,
        null=True
    )

    interview_time = models.TimeField(
        blank=True,
        null=True
    )

    admin_message = models.TextField(
        blank=True,
        null=True
    )

    applied_date = models.DateTimeField(
        auto_now_add=True
    )

    aadhaar_card = models.FileField(
        upload_to='artist_aadhaar/',
        blank=True
        )

    def __str__(self):
        return self.artist_name

# ==============================
# BEAUTICIAN BOOKING
# ==============================

class BeauticianOrder(models.Model):

    SERVICE_CHOICES = [
        ('Bridal Makeup', 'Bridal Makeup'),
        ('Party Makeup', 'Party Makeup'),
        ('Hair Styling', 'Hair Styling'),
        ('Facial & Skin Care', 'Facial & Skin Care'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    customer_name = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    beauty_service = models.CharField(
        max_length=100,
        choices=SERVICE_CHOICES
    )

    booking_date = models.DateField()

    booking_time = models.TimeField()

    message = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
