import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from actors.models import Actor


class Command(BaseCommand):

    def add_arguments(self, parser):
        parser.add_argument(
            'file_name',
            type=str,
            help='Nome do arquivo com atores',
        )

        # Código gerado automaticamente pela IA do VSCode. Depois preciso ver para que serve!
        # return super().add_arguments(parser)

    def handle(self, *args, **options):
        file_name = options['file_name']

        with open(file_name, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                nome = row['Name']
                niver = datetime.strptime(row['Birthday'], '%Y-%m-%d').date()
                pais = row['Nationality']

                self.stdout.write(self.style.NOTICE(nome))

                Actor.objects.create(
                    name = nome,
                    birthday = niver,
                    nationality = pais,
                )
        
        self.stdout.write(self.style.SUCCESS('Atores importados com sucesso!'))
