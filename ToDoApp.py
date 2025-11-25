
import customtkinter as ctk
from random import choice
from PIL import Image
from PIL.ImageOps import expand
from streamlit import sidebar

colors={"sidebar":"#59AC77",}
motivational_thoughts = {
    "Discipline is the bridge between goals and accomplishment.": "Jim Rohn",
    "The pain of discipline weighs ounces, but the pain of regret weighs tons.": "Unknown",
    "Time is the coin of your life. It is the only coin you have, and only you can determine how it will be spent. Be careful lest you let other people spend it for you.": "Carl Sandburg",
    "Without discipline, success is impossible, period.": "Lou Holtz",
    "You will never find time for anything. If you want time, you must make it.": "Charles Buxton",
    "Self-discipline is the magic power that makes you virtually unstoppable.": "Dan Kennedy",
    "The difference between a successful person and others is not a lack of strength, not a lack of knowledge, but rather a lack of will and discipline.": "Vince Lombardi",
    "A disciplined mind leads to happiness, and an undisciplined mind leads to suffering.": "Dalai Lama",
    "It is not enough to be busy; so are the ants. The question is: What are we busy about?": "Henry David Thoreau",
    "Discipline is choosing between what you want now and what you want most.": "Abraham Lincoln",
    "Waste your money and you're only out of money, but waste your time and you've wasted a part of your life.": "Michael Leboeuf",
    "Lack of direction, not lack of time, is the problem. We all have twenty-four hour days.": "Zig Ziglar",
    "Mastering others is strength. Mastering yourself is true power.": "Lao Tzu",
    "Your future is created by what you do today, not tomorrow.": "Robert Kiyosaki",
    "Discipline is the soul of an army. It makes small numbers formidable; procures success to the weak, and esteem to all.": "George Washington",
    "Don't say you don't have enough time. You have exactly the same number of hours per day that were given to Helen Keller, Pasteur, Michelangelo, Mother Teresa, Leonardo da Vinci, Thomas Jefferson, and Albert Einstein.": "H. Jackson Brown Jr.",
    "If you are disciplined, you are not worried about your motivation.": "Unknown",
    "The key is not to prioritize what's on your schedule, but to schedule your priorities.": "Stephen Covey",
    "Consistency is the true test of discipline.": "Unknown",
    "The best time to plant a tree was 20 years ago. The second best time is now.": "Chinese Proverb",
    "Discipline is the foundation upon which all success is built.": "Jim Rohn",
    "One today is worth two tomorrows.": "Benjamin Franklin",
    "The road to success is always under construction. Discipline provides the tools.": "Unknown",
    "Until we can manage time, we can manage nothing else.": "Peter Drucker",
    "Discipline is remembering what you want.": "David Allen",
    "Don't watch the clock; do what it does. Keep going.": "Sam Levenson",
    "The first and best victory is to conquer self.": "Plato",
    "The disciplined effort is the price you pay for exceptional results.": "Unknown",
    "Lost time is never found again.": "Benjamin Franklin",
    "Discipline is the single most important factor for success in any endeavor.": "Jocko Willink",
    "An hour of planning can save 10 hours of doing.": "Dale Carnegie",
    "Self-control is strength. Right thought is mastery. Calmness is power.": "James Allen",
    "The greatest thief is delay.": "Unknown",
    "The greatest test of courage on earth is to bear defeat without losing heart.": "Robert Green Ingersoll",
    "Discipline is the engine of implementation.": "Unknown",
    "The two most powerful warriors are patience and time.": "Leo Tolstoy",
    "Discipline is giving yourself a command and following it.": "Unknown",
    "Doing the tough things consistently is the essence of discipline.": "Unknown",
    "Regret for the things we did can be tempered by time; it is regret for the things we did not do that is inconsolable.": "Sydney J. Harris",
    "Discipline is freedom.": "Jocko Willink",
    "If you don't schedule it, it won't get done.": "Unknown",
    "The secret of your future is hidden in your daily routine.": "Mike Murdock",
    "Discipline imposed from the outside eventually becomes discipline within.": "Unknown",
    "The future depends on what you do today.": "Mahatma Gandhi",
    "Discipline is simply the practice of acting from a place of intention, not impulse.": "Unknown",
    "Time is what we want most, but what we use worst.": "William Penn",
    "Every disciplined effort requires a plan, a start, and consistency.": "Unknown",
    "The systematic use of time is the best remedy for all illusions.": "Johann Wolfgang von Goethe",
    "You cannot change your destination overnight, but you can change your direction overnight.": "Jim Rohn",
    "Your level of success is directly proportional to your level of discipline.": "Unknown"
}
class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        global colors
        self.title("ToDoApp")
        self.minsize(600,400)
        # Dark mode color ,fg_color="#0e111a"
        sidebar=ctk.CTkFrame(self,border_width=2,border_color=colors["sidebar"],corner_radius=0 ,width=300,fg_color=f"{colors['sidebar']}")
        sidebar.pack(side="left",fill="y")
        sidebar.pack_propagate(False)
        sidebar_widgets(sidebar)

        ##container
        imglabel=Image.open("bg.jpg")
        containerlabel=ctk.CTkImage(light_image=imglabel,dark_image=imglabel,size=(600,400))
        global motivational_thoughts
        self.container=ctk.CTkFrame(self,fg_color="#fff")
        self.container.pack(side="right",fill="both",expand=True)
        key=choice(list(motivational_thoughts.keys()))
        ctk.CTkLabel(self.container,text=f'{key}\n"{motivational_thoughts[key]}"', image=containerlabel,font=("Raleway",15,"bold")).pack(fill="both", expand=True)
        self.mainloop()



def sidebar_widgets(pframe):
    global colors
    # row and col configuration:
    pframe.columnconfigure(0,weight=1)
    pframe.rowconfigure((0,1,2),weight=1)


    img = Image.open("logo.png").resize((50,50))
    label=ctk.CTkImage(img)
    logo_frame = ctk.CTkButton(pframe, fg_color="#476EAE", text="TASK MANAGER", text_color="#D92C54", font=("Helvetica", 30, "bold"),image=label)

    logo_frame.grid(row=0,column=0,sticky="nsew",padx=10,pady=10)

    menu_frame=ctk.CTkFrame(pframe,fg_color=f"{colors['sidebar']}")
    menu_frame.grid(row=1,column=0,sticky="nsew")
    list_frame=ctk.CTkFrame(pframe,fg_color=f"{colors['sidebar']}")
    list_frame.grid(row=2,column=0,sticky="nsew")

    sidemenu_frames(menu_frame,"Menu",("Dashboard","Tasks","Schedule"))
    sidemenu_frames(list_frame,"Lists",("Work","Personal","Shopping"))

    pframe.grid_propagate(False)





def sidemenu_frames(pframe,title,content):
    pframe.columnconfigure(0,weight=1)

    pframe.rowconfigure((0,1,2,3,4),weight=1)
    ctk.CTkLabel(pframe,text=title,font=("Poppins", 15,"bold"),text_color="white",anchor="w").grid(row=0,column=0,sticky="ew",padx=25,pady=10)
    i=2

    for content in content:
        img=Image.open(f"{title.lower()}{i-1}.png")
        imagebtn=ctk.CTkImage(light_image=img,dark_image=img,size=(20,20))
        ctk.CTkButton(pframe,text=content,fg_color="#57564F",image=imagebtn,compound="left",anchor="w").grid(row=i,column=0,sticky="ew",padx=10)
        i+=1
App()


#
# import tkinter as tk
#
# class App(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Sidebar Navigation")
#         self.geometry("600x400")
#
#         # Sidebar
#         sidebar = tk.Frame(self, bg="gray", width=150)
#         sidebar.pack(side="left", fill="y")
#
#         # Main content area
#         self.container = tk.Frame(self)
#         self.container.pack(side="right", expand=True, fill="both")
#
#         # Define frames
#         self.frames = {}
#         for F in (HomeFrame, SettingsFrame, AboutFrame):
#             frame = F(self.container)
#             self.frames[F.__name__] = frame
#             frame.grid(row=0, column=0, sticky="nsew")
#
#         # Buttons to switch frames
#         tk.Button(sidebar, text="Home", command=lambda: self.show_frame("HomeFrame")).pack(fill="x")
#         tk.Button(sidebar, text="Settings", command=lambda: self.show_frame("SettingsFrame")).pack(fill="x")
#         tk.Button(sidebar, text="About", command=lambda: self.show_frame("AboutFrame")).pack(fill="x")
#
#         self.show_frame("HomeFrame")
#
#     def show_frame(self, name):
#         frame = self.frames[name]
#         frame.tkraise()
#
# class HomeFrame(tk.Frame):
#     def __init__(self, parent):
#         super().__init__(parent)
#         tk.Label(self, text="Welcome to Home").pack()
#
# class SettingsFrame(tk.Frame):
#     def __init__(self, parent):
#         super().__init__(parent)
#         tk.Label(self, text="Settings Page").pack()
#
# class AboutFrame(tk.Frame):
#     def __init__(self, parent):
#         super().__init__(parent)
#         tk.Label(self, text="About This App").pack()
#
# App().mainloop()