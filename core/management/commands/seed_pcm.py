
from django.core.management.base import BaseCommand
from django.db import transaction

from core.models import (
    ProfilOrganisasi,
    Pimpinan,
    Ranting,
    AmalUsaha,
    TautanTerkait,
    MajelisLembaga,
)


class Command(BaseCommand):
    help = 'Mengisi data awal website PCM Jebres'

    @transaction.atomic
    def handle(self, *args, **options):

        # ==========================================
        # 1. PROFIL ORGANISASI
        # ==========================================
        if not ProfilOrganisasi.objects.exists():
            ProfilOrganisasi.objects.create(
                pk=1,
                nama='Pimpinan Cabang Muhammadiyah Jebres',
                nama_singkat='PCM Jebres',
                tagline='Mengembangkan dakwah Islamiyah yang berkemajuan',
                tentang=(
                    'Pimpinan Cabang Muhammadiyah Jebres merupakan '
                    'organisasi Muhammadiyah yang berada di wilayah '
                    'Kecamatan Jebres, Kota Surakarta.'
                ),
                sejarah=(
                    'PCM Jebres merupakan bagian dari Persyarikatan '
                    'Muhammadiyah yang berada di Kecamatan Jebres, '
                    'Kota Surakarta. Awalnya, organisasi ini berawal '
                    'dari kelompok yang dahulu dikenal dengan nama '
                    'Muhammadiyah Grup Solo Timur. '
                    'Muhammadiyah Grup Solo Timur didirikan pada '
                    '18 April 1963 M.'
                ),
                visi=(
                    'Mengembangkan dakwah Islamiyah yang berkemajuan, '
                    'sehingga menjadi Cabang unggulan yang bermanfaat '
                    'bagi Umat Islam khususnya dan masyarakat pada umumnya.'
                ),
                misi=(
                    'Mengemban tugas dakwah Islamiyah di lingkungan '
                    'Jebres pada khususnya dan masyarakat luas pada umumnya.'
                ),
                alamat=(
                    'Jln. Tentara Pelajar No. 1, Kandang Sapi, '
                    'Jebres, Surakarta.'
                ),
            )
            self.stdout.write(self.style.SUCCESS(
                'Profil organisasi berhasil dibuat.'
            ))
        else:
            self.stdout.write('Profil organisasi sudah ada, dilewati.')

        # ==========================================
        # 2. PIMPINAN PCM PERIODE 2022–2027
        # ==========================================
        daftar_pimpinan = [
            ('H. Bambang Condro Haryadi, S.Pd', 'Ketua'),
            ('Prof. Dr. H. Heri Sawiji, M.Pd', 'Wakil Ketua'),
            ('Drs. Joko Hariyanto', 'Sekretaris 1'),
            ('Teguh Wahyudi, S.Sos', 'Bendahara 1'),
            ('Prof. Dr. H. Muhammad Sholahuddin, SE., Ph.D', 'Sekretaris 2'),
            ('Sri Mulyono, S.Pd., M.Si', 'Bendahara 2'),
        ]

        if not Pimpinan.objects.exists():
            for urutan, (nama, jabatan) in enumerate(daftar_pimpinan, start=1):
                Pimpinan.objects.create(
                    nama=nama,
                    jabatan=jabatan,
                    periode='2022–2027',
                    urutan=urutan,
                )
            self.stdout.write(self.style.SUCCESS(
                'Data pimpinan berhasil dibuat.'
            ))
        else:
            self.stdout.write('Data pimpinan sudah ada, dilewati.')

        # ==========================================
        # 3. MAJELIS DAN LEMBAGA
        # ==========================================
        daftar_majelis = [
            ('Majelis Tabligh', 'Sri Mulyana, S.Pd'),
            ('Majelis Tarjih', 'Drs. H. Suraji Abdullah, M.Pd'),
            ('Majelis Kesehatan & Sosial', 'Afif Jauhari, SE'),
            ('Majelis Ekonomi', 'Prof. Dr. H. Muhammad Sholahudin, SE.Ph.D'),
            ('Majelis Pendidikan & PNF', 'DR. H. Suharno, M.Pd'),
            ('Majelis Pembina Kader & AMM', 'Romansyah'),
            ('Majelis Pustaka & Literasi', 'Agus Triyono, S.Si. M.Si'),
            ('Majelis Pendayagunaan Wakaf', 'Drs. Rohadi'),
            ('Kantor Layanan Lazismu', 'Eko Listyanto Putra, S.Ag'),
            (
                'Lembaga Pemberdayaan Cabang, Ranting & Kemasyidan',
                'DR. Gunawan Setyadi',
            ),
        ]

        if not MajelisLembaga.objects.exists():
            for urutan, (nama_jabatan, nama_ketua) in enumerate(
                daftar_majelis, start=1
            ):
                MajelisLembaga.objects.create(
                    nama_jabatan=nama_jabatan,
                    nama_ketua=nama_ketua,
                    urutan=urutan,
                )
            self.stdout.write(self.style.SUCCESS(
                'Data majelis dan lembaga berhasil dibuat.'
            ))
        else:
            self.stdout.write('Data majelis sudah ada, dilewati.')

        # ==========================================
        # 4. RANTING MUHAMMADIYAH
        # ==========================================
        daftar_ranting = [
            'PRM Gandekan',
            'PRM Jagalan',
            'PRM Jebres Barat',
            'PRM Jebres Timur',
            'PRM Kampung Sewu',
            'PRM Kepatihan Kulon',
            'PRM Kepatihan Wetan',
            'PRM Mojosongo',
            'PRM Mojosongo Timur',
            'PRM Mojosongo Utara',
            'PRM Pucang Sawit',
            'PRM Purwodiningratan',
            'PRM Sudiropradjan',
            'PRM Tegalarjo',
        ]

        if not Ranting.objects.exists():
            for nama_ranting in daftar_ranting:
                Ranting.objects.create(
                    nama_ranting=nama_ranting,
                )
            self.stdout.write(self.style.SUCCESS(
                'Data ranting berhasil dibuat.'
            ))
        else:
            self.stdout.write('Data ranting sudah ada, dilewati.')

        # ==========================================
        # 5. AMAL USAHA MUHAMMADIYAH
        # ==========================================
        daftar_amal_usaha = [
            'SD Muhammadiyah 4 Kandangsapi',
            'SMP Muhammadiyah 7 Surakarta',
        ]

        if not AmalUsaha.objects.exists():
            for nama in daftar_amal_usaha:
                AmalUsaha.objects.create(
                    nama=nama,
                    bidang=AmalUsaha.Bidang.PENDIDIKAN,
                    alamat=(
                        'Jalan Tentara Pelajar No. 1, '
                        'Kandangsapi, Jebres, Surakarta.'
                    ),
                )
            self.stdout.write(self.style.SUCCESS(
                'Data amal usaha berhasil dibuat.'
            ))
        else:
            self.stdout.write('Data amal usaha sudah ada, dilewati.')

        # ==========================================
        # 6. TAUTAN TERKAIT
        # ==========================================
        daftar_tautan = [
            ('Muhammadiyah', 'https://muhammadiyah.or.id/'),
            ('Suara Muhammadiyah', 'https://suaramuhammadiyah.id/'),
            ('Lazismu', 'https://lazismu.org/'),
        ]

        if not TautanTerkait.objects.exists():
            for urutan, (nama, url) in enumerate(daftar_tautan, start=1):
                TautanTerkait.objects.create(
                    nama=nama,
                    url=url,
                    urutan=urutan,
                )
            self.stdout.write(self.style.SUCCESS(
                'Data tautan terkait berhasil dibuat.'
            ))
        else:
            self.stdout.write('Data tautan sudah ada, dilewati.')

        self.stdout.write(self.style.SUCCESS(
            'Proses seed PCM Jebres selesai.'
        ))
