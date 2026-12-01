from django.contrib import admin
from .models import PesanMasuk

@admin.register(PesanMasuk)
class PesanMasukAdmin(admin.ModelAdmin):
    list_display = (
        'nama',
        'email',
        'subjek',
        'waktu_kirim',
        'sudah_dibaca',
    )

    list_display_links = ('nama', 'subjek')

    search_fields = (
        'nama',
        'email',
        'subjek',
        'pesan',
    )

    list_filter = (
        'sudah_dibaca',
        'waktu_kirim',
    )

    ordering = ('-waktu_kirim',)
    list_per_page = 20
    list_editable = ('sudah_dibaca',)
    date_hierarchy = 'waktu_kirim'
    empty_value_display = '-'

    readonly_fields = ('waktu_kirim',)

    fieldsets = (
        ('Informasi Pengirim', {
            'fields': ('nama', 'email', 'subjek')
        }),
        ('Isi Pesan', {
            'fields': ('pesan',)
        }),
        ('Status Pesan', {
            'fields': ('waktu_kirim', 'sudah_dibaca')
        }),
    )