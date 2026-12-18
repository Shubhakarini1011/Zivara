from django.contrib import admin
from .models import (
    Myzivara,
    MehandiDesign,
    BookingService,
    HomePage,
    Service,
    BeauticianImage,
    MehandiBooking,
    MehandiOrder,
    MehandiOrderItem,
    ArtistApplication,
    BeauticianOrder
)


admin.site.register(Myzivara)
admin.site.register(BookingService)
admin.site.register(MehandiBooking)


@admin.register(MehandiDesign)
class MehandiDesignAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price')


@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    list_display = ('id', 'intro_heading', 'footer_text')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'service_name')


@admin.register(BeauticianImage)
class BeauticianImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')


class MehandiOrderItemInline(admin.TabularInline):
    model = MehandiOrderItem
    extra = 0


@admin.register(MehandiOrder)
class MehandiOrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer_name',
        'phone',
        'booking_date',
        'total_amount',
        'payment_method',
        'created_at'
    )

    inlines = [MehandiOrderItemInline]
@admin.register(ArtistApplication)
class ArtistApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'artist_name',
        'email',
        'phone',
        'specialization',
        'status',
        'interview_date',
        'interview_time',
        'applied_date',
    )

    list_filter = (
        'specialization',
        'status',
    )

    search_fields = (
        'artist_name',
        'email',
        'phone',
    )

    readonly_fields = (
        'applied_date',
    )

    fields = (
        'user',
        'artist_name',
        'email',
        'phone',
        'address',
        'specialization',
        'experience',
        'resume',
        'certificate',
        'work_sample',
        'status',
        'interview_date',
        'interview_time',
        'admin_message',
        'applied_date',
    )
@admin.register(BeauticianOrder)
class BeauticianOrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer_name',
        'phone',
        'beauty_service',
        'booking_date',
        'booking_time',
        'status',
        'created_at',
    )

    list_filter = (
        'beauty_service',
        'status',
        'booking_date',
    )

    search_fields = (
        'customer_name',
        'phone',
        'user__username',
    )

    list_editable = ('status',)

    readonly_fields = ('created_at',)
