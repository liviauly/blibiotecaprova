from rest_framework import serializers
from .models import Emprestimo

class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome  = serializers.CharField(source='leitor.nome',  read_only=True)
    livro_titulo = serializers.CharField(source='livro.titulo', read_only=True)

    class Meta:
        model  = Emprestimo
        fields = [
            'id', 'data_emprestimo', 'data_devolucao', 'status',
            'leitor', 'leitor_nome', 'livro', 'livro_titulo',
        ]

    def validate(self, data):
        instance = self.instance
        
        dt_emp = data.get('data_emprestimo',
                          getattr(instance, 'data_emprestimo', None))
        dt_dev = data.get('data_devolucao',
                          getattr(instance, 'data_devolucao', None))
        if dt_emp and dt_dev and dt_dev <= dt_emp:
            raise serializers.ValidationError(
                'A data de devolução precisa ser depois da data do empréstimo.'
            )
        return data