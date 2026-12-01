from rest_framework import serializers
from .models import Agenda


class AgendaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agenda
        fields = [
            'id',
            'nama_kegiatan',
            'waktu_mulai',
            'jadwal_rutin',
            'tempat',
            'keterangan',
        ]
