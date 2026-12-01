from django.contrib import admin
from .models import Berita, Agenda, Dokumen
from django import forms
from django.utils.html import format_html

# Pengaturan tampilan berita di Django Admin
@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display = (
        'judul',
        'status',
        'tanggal_terbit',
        'gambar_sampul_preview',
    )
    list_display_links = ('judul',)
    search_fields = ('judul', 'ringkasan', 'isi')
    list_filter = ('status', 'tanggal_terbit')
    prepopulated_fields = {'slug': ('judul',)}
    date_hierarchy = 'tanggal_terbit'
    ordering = ('-tanggal_terbit',)
    list_per_page = 20
    list_editable = ('status',)
    empty_value_display = '-'
    fieldsets = (
        ('Informasi Berita', {
            'fields': (
                'judul',
                'slug',
                'ringkasan',
                'isi',
            )
        }),
        ('Media Berita', {
            'fields': ('gambar_sampul',)
        }),
        ('Publikasi', {
            'fields': (
                'status',
                'tanggal_terbit',
            )
        }),
    )

    @admin.display(description='Pratinjau Sampul')
    def gambar_sampul_preview(self, obj):
        if obj.gambar_sampul:
            return format_html(
                '<img src="{}" width="90" height="60" '
                'style="object-fit: cover; border-radius: 6px;" />',
                obj.gambar_sampul.url
            )
        return '-'

class AgendaAdminForm(forms.ModelForm):
    class Meta:
        model = Agenda
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()

        waktu_mulai = cleaned_data.get('waktu_mulai')
        jadwal_rutin = cleaned_data.get('jadwal_rutin')

        if waktu_mulai and jadwal_rutin:
            raise forms.ValidationError(
                'Kegiatan tidak boleh memiliki waktu mulai '
                'dan jadwal rutin sekaligus.'
            )

        if not waktu_mulai and not jadwal_rutin:
            raise forms.ValidationError(
                'Isi salah satu: waktu mulai atau jadwal rutin.'
            )

        return cleaned_data

# Pengaturan tampilan agenda
@admin.register(Agenda)
class AgendaAdmin(admin.ModelAdmin):
    form = AgendaAdminForm
    list_display = (
        'nama_kegiatan',
        'waktu_mulai',
        'jadwal_rutin',
        'tempat',
    )

    list_display_links = ('nama_kegiatan',)

    search_fields = (
        'nama_kegiatan',
        'tempat',
        'keterangan',
        'jadwal_rutin',
    )

    list_filter = ('waktu_mulai',)

    date_hierarchy = 'waktu_mulai'

    ordering = ('waktu_mulai', 'nama_kegiatan')

    list_per_page = 20

    empty_value_display = '-'

    fieldsets = (
        ('Informasi Kegiatan', {
            'fields': (
                'nama_kegiatan',
                'tempat',
                'keterangan',
            ),
        }),
        ('Jadwal Kegiatan', {
            'fields': (
                'waktu_mulai',
                'jadwal_rutin',
            ),
            'description': (
                'Isi waktu mulai untuk kegiatan dengan tanggal tertentu. '
                'Jika kegiatan rutin, isi jadwal rutin dan kosongkan waktu mulai.'
            ),
        }),
    )

# Pengaturan tampilan dokumen
@admin.register(Dokumen)
class DokumenAdmin(admin.ModelAdmin):
    list_display = ('judul', 'tanggal_unggah')
    list_display_links = ('judul',)
    search_fields = ('judul', 'keterangan')
    date_hierarchy = 'tanggal_unggah'
    ordering = ('-tanggal_unggah',)
    list_per_page = 20
    empty_value_display = '-'
