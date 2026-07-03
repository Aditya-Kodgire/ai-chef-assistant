# 🍳 AI Chef Assistant

An AI-powered recipe generator that creates delicious recipes based on the ingredients available with the user.

---

## 📌 Features

- 🥗 Generates recipes from user-provided ingredients
- 🍽️ Step-by-step cooking instructions
- 🔥 Estimated nutritional information (Calories, Protein, Carbs, Fat)
- ⏱️ Cooking time estimation
- ⭐ Difficulty level estimation
- 🤖 Powered by Google's Gemini AI
- 🌐 Interactive web interface using Streamlit

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini API
- python-dotenv

---

## 📂 Project Structure

```text
ai-chef-assistant/
│
├── app.py
├── chef_agent.py
├── nutrition.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-chef-assistant.git
cd ai-chef-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## ▶️ Run the application

```bash
streamlit run app.py
```

---

## 📸 Example Input

```text
2 eggs
1 onion
2 slices bread
1 tbsp butter
```

---

## 📸 Example Output

- Recipe Name
- Ingredients Used
- Cooking Instructions
- Estimated Nutrition Information
- Cooking Time
- Difficulty Level
- Cooking Tips

---

## 🔮 Future Improvements

- Upload an image of ingredients
- Weekly meal planner
- Real nutrition tracking using USDA API
- Shopping list generation
- User dietary preferences
- Multi-agent architecture

---

## 👨‍💻 Author

**Aditya Kodgire**

First-year B.Tech CSE student passionate about AI, software development, and building solution-focused applications.

---