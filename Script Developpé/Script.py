import google.generativeai as genai
import itertools
import threading
import time
import sys

# Remplace par ta clé API Gemini
genai.configure(api_key="AIzaSyDyrLsUvZ3WseySCUkr8E5-gWxAasIelvA")

# Choisis le modèle Gemini gratuit
model = genai.GenerativeModel('gemini-1.5-pro-latest')

def demander_gemini(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Erreur : {e}"

# Animation pendant la réponse de Gemini
def animation():
    for c in itertools.cycle(['|', '/', '-', '\\']):
        if done:
            break
        sys.stdout.write(f'\rGemini réfléchit... {c}')
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write('\r')

def main():
    print("✨🤖 Bienvenue dans votre assistant intelligent Gemini ! 🤖✨")
    print("Comment puis-je vous aidez aujourd'hui ? ou tapez 'Quitter' pour mettre fin à la conversation.\n")

    while True:
        try:
            user_input = input("🧑 Vous : ")
            if user_input.lower() == 'Quitter':
                print("🌟 Merci d'avoir discuté avec moi ! À très bientôt, prenez soin de vous ! 🌟")
                break

            global done
            done = False

            t = threading.Thread(target=animation)
            t.start()

            reponse_gemini = demander_gemini(user_input)

            done = True
            t.join()

            print(f"🤖 Gemini : {reponse_gemini}\n")

        except KeyboardInterrupt:
            print("\n🚨 Discussion interrompue par l'utilisateur. À bientôt !")
            break
        except Exception as e:
            print(f"⚠️ Une erreur est survenue : {e}")

if __name__ == "__main__":
    done = False
    main()
