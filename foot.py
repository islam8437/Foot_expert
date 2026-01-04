from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from datetime import datetime
import json
import os
from dotenv import load_dotenv

load_dotenv()
class FootballExpertAgent:
    def __init__(self):
        # Initialisation de l'agent avec spécialisation football
        self.agent = Agent(
            model=Groq(id="llama-3.3-70b-versatile"),
            name="FootballExpert",
            description=(
                "Vous êtes un expert en football avec une connaissance encyclopédique "
                "du football mondial, actuel et historique. "
                "Vous citez toujours vos sources "
                
            ),
            tools=[DuckDuckGoTools()],
            markdown=True,
            instructions=[
                "Pour les questions de quiz, donnez d'abord la réponse directe",
                "Utilisez la recherche web pour vérifier les informations récentes",
            ]
        )
        
        # Contexte footballistique initial
        self.football_context = {
            "current_year": datetime.now().year,
            "major_leagues": ["Premier League", "La Liga", "Serie A", "Bundesliga", "Ligue 1"],
            "major_tournaments": ["Coupe du Monde", "Euro", "Champions League", "Copa America"]
        }
    
    def format_quiz_response(self, question, answer, explanation, context=None):
        """Formate une réponse de quiz de manière structurée"""
        response = f"**Question :** {question}\n\n"
        response += f"## ✅ Réponse : {answer}\n\n"
        response += f"## 📚 Explication :\n{explanation}\n\n"
        
        if context:
            response += f"## 🌍 Contexte :\n{context}\n\n"
        
        # Ajouter un séparateur
        response += "---\n"
        return response
    
    def ask_quiz_question(self, question):
        """Pose une question de quiz à l'agent"""
        # Préfixe pour orienter la réponse
        prompt = f"""
        QUESTION DE QUIZ FOOTBALL : {question}
        
        Veuillez :
        1. Donner la réponse exacte d'abord
        3. Fournir le contexte historique si nécessaire
        
        Année actuelle : {self.football_context['current_year']}
        """
        
        return self.agent.run(prompt)
    
    def get_player_info(self, player_name):
        """Obtenir des informations sur un joueur spécifique"""
        prompt = f"""
        Donnez-moi des informations complètes sur le joueur de football : {player_name}
        
        Inclure :
        - Date et lieu de naissance
        - Poste
        - Clubs principaux
        - Palmarès
        - Statistiques marquantes
        - Records importants
        """
        
        return self.agent.run(prompt)
    
    def get_match_history(self, team1, team2):
        """Obtenir l'historique des confrontations entre deux équipes"""
        prompt = f"""   
        Historique des confrontations entre {team1} et {team2} :
        
        Inclure :
        - Derniers matchs avec scores
        - Tendances historiques
        - Matchs marquants
        - Statistiques des confrontations
        """
        
        return self.agent.run(prompt)
    
    def get_tournament_winners(self, tournament, year=None):
        """Obtenir les vainqueurs d'un tournoi"""
        if year:
            prompt = f"Qui a gagné {tournament} en {year} ? Donnez des détails sur le match final, le score et le MVP."
        else:
            prompt = f"Listez les vainqueurs de {tournament} depuis 2000 avec les scores des finales."
        
        return self.agent.run(prompt)

# Exemple d'utilisation
if __name__ == "__main__":
    # Créer l'agent expert football
    football_agent = FootballExpertAgent()
    
    print("=" * 60)
    print("🤖 AGENT EXPERT FOOTBALL - QUIZ MASTER")
    print("=" * 60)
    
print('Entre votre question de quiz football ci-dessous :\n')
screen_input = input("Votre question : ")
    
questin_response = football_agent.ask_quiz_question(screen_input)
print(questin_response)
