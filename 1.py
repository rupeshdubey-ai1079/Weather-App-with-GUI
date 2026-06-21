import tkinter as tk
from tkinter import messagebox
import requests

def get_weather():
    city = city_entry.get().strip()
    
    if not city or city == "Enter city name...":
        messagebox.showerror("Error", "Please enter a city name!")
        return
    
    API_KEY = "your_api_key_here"
    
    if API_KEY == "your_api_key_here":
        messagebox.showwarning(
            "API Key Missing!",
            "Please get free API key from:\nhttps://openweathermap.org/api"
        )
        return
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        
        if data["cod"] == 200:
            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            description = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]
            country = data["sys"]["country"]
            
            result_label.config(
                text=f"📍 {city.upper()}, {country}\n\n"
                     f"🌡️ Temperature : {temp}°C\n"
                     f"🤔 Feels Like  : {feels_like}°C\n"
                     f"💧 Humidity    : {humidity}%\n"
                     f"🌤️ Weather     : {description.capitalize()}\n"
                     f"💨 Wind Speed  : {wind_speed} m/s"
            )
        else:
            messagebox.showerror("Error", f"City '{city}' not found!")
            
    except requests.exceptions.ConnectionError:
        messagebox.showerror("Error", "❌ No Internet Connection!")
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong!\n{e}")

# ============ GUI SETUP ============
root = tk.Tk()
root.title("🌦️ Weather App")
root.geometry("420x430")
root.configure(bg="#1e3a5f")
root.resizable(False, False)

# ✅ YEH LINE ADD KI HAI - Mac Fix
root.lift()
root.attributes('-topmost', True)    # ✅ Window upar aayegi
root.after(500, lambda: root.attributes('-topmost', False))  # ✅ Phir normal
root.focus_force()                   # ✅ Focus milega

# Title
tk.Label(root, text="🌦️ Weather App",
         font=("Arial", 22, "bold"),
         bg="#1e3a5f", fg="white").pack(pady=20)

# Entry Box
city_entry = tk.Entry(root, font=("Arial", 14),
                       width=25, bd=3, relief="groove",
                       justify="center")
city_entry.pack(pady=10)
city_entry.insert(0, "Enter city name...")
city_entry.bind("<FocusIn>", lambda e: city_entry.delete(0, "end")
                if city_entry.get() == "Enter city name..." else None)

# Search Button
tk.Button(root,
          text="Get Weather 🔍",
          font=("Arial", 13, "bold"),
          bg="#4CAF50", fg="white",
          padx=15, pady=8,
          command=get_weather,
          cursor="hand2",
          relief="flat").pack(pady=15)

# Result Box
result_frame = tk.Frame(root, bg="#102a43",
                          bd=2, relief="groove")
result_frame.pack(padx=20, pady=5, fill="both", expand=True)

result_label = tk.Label(result_frame,
                          text="🔎 Enter a city and click search...",
                          font=("Arial", 12),
                          bg="#102a43", fg="#00FF7F",
                          justify="left",
                          padx=20, pady=20)
result_label.pack(fill="both", expand=True)

# Footer
tk.Label(root,
         text="Data from OpenWeatherMap",
         font=("Arial", 9),
         bg="#1e3a5f", fg="#888888").pack(pady=5)

root.mainloop()