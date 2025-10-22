from django.test import TestCase
from django.urls import reverse
from .models import Tache


class TacheTests(TestCase):
    def setUp(self):
        # Création d'une tâche pour les tests
        self.tache = Tache.objects.create(
            titre="Tâche de test",
            description="Description de test"
        )

    def test_page_liste_taches_status_code(self):
        """
        Vérifie que la page listant les tâches se charge correctement (code 200)
        """
        url = reverse('liste_taches')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Liste des tâches")

    def test_creation_tache_via_post(self):
        """
        Vérifie que la création d'une nouvelle tâche via POST fonctionne
        et redirige bien l'utilisateur vers la liste.
        """
        url = reverse('creer_tache')
        data = {
            'titre': 'Nouvelle tâche test',
            'description': 'Ceci est une tâche créée par un test automatique',
            'termine': False,
        }
        response = self.client.post(url, data)
        
        # Vérifie la redirection
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('liste_taches'))

        # Vérifie que la tâche a bien été créée en base
        self.assertTrue(Tache.objects.filter(titre='Nouvelle tâche test').exists())
