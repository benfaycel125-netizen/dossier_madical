from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivymd.uix.button import MDRaisedButton, MDFlatButton
from kivymd.uix.card import MDCard
from kivy.uix.image import Image
from kivy.core.window import Window
from kivymd.uix.textfield import MDTextField
from kivymd.uix.label import MDLabel
from kivymd.uix.dialog import MDDialog
from kivy.uix.behaviors import ButtonBehavior

# ------------------- الشاشات -------------------
class LoginMedecinScreen(Screen):
    pass

class DashboardScreen(Screen):
    pass

class ServicesScreen(Screen):
    pass

class ChambresScreen(Screen):
    pass

class PatientScreen(Screen):
    pass

# ------------------- KV -------------------
KV = '''
<LoginMedecinScreen>:
    FloatLayout:
        Image:
            source: "assets/images/bg_medical.jpg"
            allow_stretch: True
            keep_ratio: False
        
        MDCard:
            size_hint: 0.85, None
            height: "400dp"
            pos_hint: {"center_x": 0.5, "center_y": 0.5}
            radius: [20]
            elevation: 12
            md_bg_color: 1,1,1,0.85
            
            MDBoxLayout:
                orientation: "vertical"
                padding: "30dp"
                spacing: "20dp"
                
                MDLabel:
                    text: "Connexion Médecin"
                    halign: "center"
                    font_style: "H4"
                
                MDTextField:
                    id: nom_medecin
                    hint_text: "Nom du médecin"
                    icon_right: "account"
                
                MDTextField:
                    id: login_medecin
                    hint_text: "Identifiant"
                    icon_right: "card-account-details"
                
                MDTextField:
                    id: mdp_medecin
                    hint_text: "Mot de passe"
                    password: True
                    icon_right: "lock"
                
                MDRaisedButton:
                    text: "SE CONNECTER"
                    pos_hint: {"center_x": 0.5}
                    on_release: app.root.current = "dashboard"

<DashboardScreen>:
    FloatLayout:
        Image:
            source: "assets/images/bg_medical.jpg"
            allow_stretch: True
            keep_ratio: False
        
        MDRaisedButton:
            text: "Retour"
            pos_hint: {"x": 0.02, "top": 0.97}
            size_hint: None, None
            size: "140dp", "55dp"
            md_bg_color: 0.2, 0.5, 0.9, 1
            font_size: "18sp"
            elevation: 10
            on_release: app.root.current = "login"
        
        MDRaisedButton:
            text: "Ouvrir Services"
            pos_hint: {"center_x":0.5, "center_y":0.5}
            on_release: app.root.current = "services"

<ServicesScreen>:
    FloatLayout:
        Image:
            source: "assets/images/bg_medical.jpg"
            allow_stretch: True
            keep_ratio: False
        
        MDRaisedButton:
            text: "Retour"
            pos_hint: {"x": 0.02, "top": 0.97}
            size_hint: None, None
            size: "140dp", "55dp"
            md_bg_color: 0.2, 0.5, 0.9, 1
            font_size: "18sp"
            elevation: 10
            on_release: app.root.current = "dashboard"
        
        MDBoxLayout:
            orientation: "vertical"
            padding: 10
            spacing: 10
            
            MDLabel:
                text: "Services Médicaux"
                halign: "center"
                font_style: "H4"
                size_hint_y: None
                height: "60dp"
            
            ScrollView:
                MDGridLayout:
                    id: grid_services
                    cols: 3
                    spacing: 15
                    padding: 15
                    size_hint_y: None
                    height: self.minimum_height

<ChambresScreen>:
    BoxLayout:
        orientation: "vertical"
        
        canvas.before:
            Rectangle:
                source: "assets/images/bg_medical.jpg"
                pos: self.pos
                size: self.size
        
        BoxLayout:
            size_hint_y: None
            height: "60dp"
            padding: [10, 10, 10, 0]
            spacing: 10
            
            MDRaisedButton:
                text: "Retour"
                size_hint: None, None
                size: "140dp", "55dp"
                md_bg_color: 0.2, 0.5, 0.9, 1
                font_size: "18sp"
                elevation: 10
                on_release: app.root.current = "services"
            
            Widget:
        
        MDLabel:
            text: "Chambres d'Hospitalisation"
            halign: "center"
            font_style: "H4"
            size_hint_y: None
            height: "50dp"
        
        MDCard:
            size_hint_y: None
            height: "80dp"
            md_bg_color: 1, 1, 1, 1
            elevation: 8
            radius: [10]
            padding: 15
            pos_hint: {"center_x": 0.5}
            size_hint_x: 0.98
            
            BoxLayout:
                spacing: 15
                
                MDTextField:
                    id: search_field
                    hint_text: "Rechercher patient..."
                    mode: "rectangle"
                    size_hint_x: 0.6
                    fill_color: 1, 1, 1, 1
                    on_text: app.search_patient(self.text)
                
                MDRaisedButton:
                    text: "+ Nouveau Patient"
                    size_hint_x: 0.4
                    md_bg_color: 1, 0.6, 0, 1
                    font_size: "15sp"
                    on_release: app.root.current = "patient"
        
        ScrollView:
            MDBoxLayout:
                id: chambres_container
                orientation: "vertical"
                spacing: 10
                padding: 15
                size_hint_y: None
                height: self.minimum_height

<PatientScreen>:
    FloatLayout:
        Image:
            source: "assets/images/bg_medical.jpg"
            allow_stretch: True
            keep_ratio: False
        
        MDRaisedButton:
            text: "Retour"
            pos_hint: {"x": 0.02, "top": 0.97}
            size_hint: None, None
            size: "140dp", "55dp"
            md_bg_color: 0.2, 0.5, 0.9, 1
            font_size: "18sp"
            elevation: 10
            on_release: app.root.current = "chambres"
        
        ScrollView:
            pos_hint: {"top": 0.88}
            size_hint_y: 0.88
            MDBoxLayout:
                orientation: "vertical"
                spacing: 20
                padding: 20
                size_hint_y: None
                height: self.minimum_height
                
                MDLabel:
                    text: "Fiche Patient"
                    halign: "center"
                    font_style: "H4"
                
                MDCard:
                    size_hint_y: None
                    height: "500dp"
                    padding: 20
                    radius: [15]
                    md_bg_color: 1,1,1,1
                    elevation: 10
                    
                    MDBoxLayout:
                        orientation: "vertical"
                        spacing: 10
                        
                        BoxLayout:
                            size_hint_y: None
                            height: "120dp"
                            spacing: 10
                            
                            MDCard:
                                size_hint_x: 0.3
                                radius: [10]
                                elevation: 5
                                
                                FloatLayout:
                                    Image:
                                        id: patient_photo
                                        source: ""
                                        allow_stretch: True
                                        keep_ratio: True
                                    
                                    MDIconButton:
                                        icon: "camera-plus"
                                        pos_hint: {"center_x": 0.5, "center_y": 0.5}
                                        on_release: app.select_patient_photo()
                                        md_bg_color: 0.2, 0.6, 1, 0.8
                                        theme_text_color: "Custom"
                                        text_color: 1,1,1,1
                            
                            MDBoxLayout:
                                orientation: "vertical"
                                spacing: 5
                                size_hint_x: 0.7
                                
                                MDTextField:
                                    id: nom
                                    hint_text: "Nom"
                                    mode: "rectangle"
                                    fill_color: 1,1,1,1
                                    line_color: 0,0,0,1
                                
                                MDTextField:
                                    id: prenom
                                    hint_text: "Prénom"
                                    mode: "rectangle"
                                    fill_color: 1,1,1,1
                                    line_color: 0,0,0,1
                        
                        MDTextField:
                            id: age
                            hint_text: "Âge"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                        
                        MDTextField:
                            id: groupe_sanguin
                            hint_text: "Groupe sanguin"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                        
                        MDTextField:
                            id: taille
                            hint_text: "Taille (cm)"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                        
                        MDTextField:
                            id: poids
                            hint_text: "Poids (kg)"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                
                MDCard:
                    size_hint_y: None
                    height: "450dp"
                    padding: 10
                    radius: [10]
                    md_bg_color: 1,1,1,0.9
                    elevation: 8
                    
                    MDBoxLayout:
                        orientation: "vertical"
                        spacing: 10
                        
                        MDLabel:
                            text: "Pre opératoire"
                            halign: "center"
                            font_style: "H6"
                        
                        MDTextField:
                            hint_text: "Diagnostic"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                        
                        MDTextField:
                            hint_text: "Observation"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                        
                        MDTextField:
                            hint_text: "Bilan"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                        
                        MDTextField:
                            hint_text: "Les avis des médecins"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                        
                        BoxLayout:
                            size_hint_y: None
                            height: "120dp"
                            spacing: 10
                            
                            MDCard:
                                radius: [10]
                                elevation: 3
                                
                                FloatLayout:
                                    Image:
                                        id: irm_image
                                        source: ""
                                        allow_stretch: True
                                        keep_ratio: True
                                    
                                    MDIconButton:
                                        icon: "camera-plus"
                                        pos_hint: {"center_x": 0.5, "center_y": 0.5}
                                        on_release: app.select_image('irm_ray')
                                        md_bg_color: 0.2, 0.6, 1, 0.8
                                        theme_text_color: "Custom"
                                        text_color: 1,1,1,1
                
                MDCard:
                    size_hint_y: None
                    height: "250dp"
                    padding: 10
                    radius: [10]
                    md_bg_color: 1,1,1,0.9
                    elevation: 8
                    
                    MDBoxLayout:
                        orientation: "vertical"
                        spacing: 10
                        
                        MDLabel:
                            text: "Opération"
                            halign: "center"
                            font_style: "H6"
                        
                        MDTextField:
                            hint_text: "Geste fait"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                        
                        MDTextField:
                            hint_text: "Matériel utilisé"
                            mode: "rectangle"
                            fill_color: 1,1,1,1
                            line_color: 0,0,0,1
                
                MDCard:
                    size_hint_y: None
                    height: "350dp"
                    padding: 10
                    radius: [10]
                    id: post_op_card
                    md_bg_color: 1,1,1,0.9
                    elevation: 8
                    
                    MDBoxLayout:
                        orientation: "vertical"
                        spacing: 10
                        
                        MDLabel:
                            text: "Post opératoire"
                            halign: "center"
                            font_style: "H6"
                            size_hint_y: None
                            height: "40dp"
'''

# قائمة الخدمات مع أسماء الصور
SERVICES_LIST = [
    ("assets/services/orthopedie.png", "Orthopédie", "chambres"),
    ("assets/services/cardiologie.png", "Cardiologie", "chambres"),
    ("assets/services/eye.png", "Ophtalmologie", "chambres"),
    ("assets/services/umc_urgences.png", "UMC Urgences", "chambres"),
    ("assets/services/maternity.png", "Maternité", "chambres"),
    ("assets/services/hematology.png", "Hématologie", "chambres"),
    ("assets/services/orl.png", "ORL", "chambres"),
    ("assets/services/oncologie.png", "Oncologie", "chambres"),
    ("assets/services/pediatrie.png", "Pédiatrie", "chambres"),
    ("assets/services/stomatologie.png", "Stomatologie", "chambres"),
    ("assets/services/gastro_enterologie.png", "Gastro-entérologie", "chambres"),
    ("assets/services/infection.png", "Infection", "chambres")
]

class ImageButton(ButtonBehavior, Image):
    """صورة قابلة للنقر"""
    pass

class MedicalApp(MDApp):
    patient_data = {}
    current_patient_screen = None
    
    def build(self):
        # تحميل KV أولاً
        Builder.load_string(KV)
        
        sm = ScreenManager()
        sm.add_widget(LoginMedecinScreen(name="login"))
        sm.add_widget(DashboardScreen(name="dashboard"))
        sm.add_widget(ServicesScreen(name="services"))
        sm.add_widget(ChambresScreen(name="chambres"))
        
        patient_screen = PatientScreen(name="patient")
        sm.add_widget(patient_screen)
        self.current_patient_screen = patient_screen
        
        self.add_services(sm.get_screen("services"), sm)
        self.add_chambres(sm.get_screen("chambres"), sm)
        self.add_post_op_table(patient_screen)
        
        return sm
    
    def add_services(self, screen, sm):
        """إضافة كروت الخدمات بالصور"""
        grid = screen.ids.grid_services
        
        for img_path, name, next_screen in SERVICES_LIST:
            # إنشاء بطاقة للخدمة
            card = MDCard(
                size_hint_y=None, 
                height="200dp",
                radius=[15], 
                elevation=8, 
                padding=5
            )
            
            # صندوق رأسي
            box = BoxLayout(orientation="vertical", spacing=5)
            
            # صورة قابلة للنقر
            img_btn = ImageButton(
                source=img_path,
                allow_stretch=True,
                keep_ratio=True,
                size_hint_y=0.75
            )
            img_btn.bind(on_release=lambda x, sm=sm: setattr(sm, 'current', 'chambres'))
            
            # عنوان الخدمة
            label = MDLabel(
                text=name,
                halign="center",
                size_hint_y=0.25,
                font_style="Body1"
            )
            
            box.add_widget(img_btn)
            box.add_widget(label)
            card.add_widget(box)
            grid.add_widget(card)
    
    def add_chambres(self, screen, sm):
        """إضافة كروت الغرف بتصميم مشابه للنموذج"""
        container = screen.ids.chambres_container
        total_chambres = 18
        
        for i in range(1, total_chambres + 1):
            lits = 2 if i != total_chambres else 1
            
            # البطاقة الخارجية للغرفة
            card = MDCard(
                size_hint_y=None, 
                height="140dp",
                radius=[8], 
                elevation=3, 
                padding=12,
                md_bg_color=(1, 1, 1, 1)
            )
            
            # Layout رئيسي
            main_box = BoxLayout(orientation="vertical", spacing=8)
            
            # عنوان الغرفة
            header = MDLabel(
                text=f"Chambre {i}",
                halign="left",
                font_style="Body1",
                bold=True,
                size_hint_y=None,
                height="25dp",
                theme_text_color="Custom",
                text_color=(0.1, 0.3, 0.6, 1)
            )
            main_box.add_widget(header)
            
            # صندوق الأسرّة (أفقي)
            lits_box = BoxLayout(
                orientation="horizontal", 
                spacing=10, 
                size_hint_y=None, 
                height="95dp"
            )
            
            # السرير الأول (الأيسر)
            lit1 = self.create_lit_card("Lit côté porte", sm, i, 1, lits == 1)
            lits_box.add_widget(lit1)
            
            # السرير الثاني (الأيمن) - إذا كان موجود
            if lits == 2:
                lit2 = self.create_lit_card("Lit côté fenêtre", sm, i, 2, False)
                lits_box.add_widget(lit2)
            
            main_box.add_widget(lits_box)
            card.add_widget(main_box)
            container.add_widget(card)
    
    def create_lit_card(self, title, sm, chambre, lit_num, is_single):
        """إنشاء كرت للسرير"""
        lit_card = MDCard(
            size_hint_x=1 if is_single else 0.5,
            radius=[6],
            elevation=2,
            padding=12,
            md_bg_color=(0.96, 0.96, 0.96, 1)
        )
        
        lit_box = BoxLayout(orientation="vertical", spacing=10)
        
        # اسم السرير
        lit_box.add_widget(MDLabel(
            text=title,
            halign="center",
            font_size="15sp",
            bold=True,
            size_hint_y=0.45
        ))
        
        # زر الحالة
        btn = MDRaisedButton(
            text="Libre",
            size_hint=(1, 0.45),
            md_bg_color=(0.3, 0.75, 0.3, 1),
            font_size="15sp",
            pos_hint={"center_x": 0.5},
            on_release=lambda x, sm=sm: self.open_lit(sm, chambre, lit_num)
        )
        lit_box.add_widget(btn)
        
        lit_card.add_widget(lit_box)
        return lit_card
    
    def search_patient(self, text):
        """البحث عن مريض"""
        print(f"البحث عن: {text}")
        # هنا يمكن إضافة منطق البحث لاحقاً
        # مثلاً فلترة الغرف حسب اسم المريض
    
    def open_lit(self, sm, chambre, lit):
        """فتح صفحة المريض عند الضغط على السرير"""
        print(f"فتح السرير {lit} في الغرفة {chambre}")
        sm.current = 'patient'
    
    def show_lits(self, chambre, nb_lits):
        """عرض معلومات الغرفة"""
        MDDialog(
            title=f"Chambre {chambre}",
            text=f"Nombre de lits: {nb_lits}\n" + "🛏️ "*nb_lits
        ).open()
    
    def add_post_op_table(self, patient_screen):
        """إضافة جدول ما بعد العملية"""
        from kivy.clock import Clock
        
        def create_table(dt):
            try:
                post_card = patient_screen.ids.post_op_card
                
                # مسح أي محتوى سابق
                post_card.clear_widgets()
                
                # إنشاء container
                container = BoxLayout(orientation="vertical", spacing=5, padding=10)
                
                # إنشاء الجدول
                grid = GridLayout(
                    cols=4, 
                    spacing=8, 
                    size_hint_y=None,
                )
                grid.bind(minimum_height=grid.setter('height'))
                
                # رؤوس الأعمدة
                headers = ["Jour", "Medicament", "TA", "Temp°C"]
                for h in headers:
                    lbl = MDLabel(
                        text=h, 
                        halign="center",
                        bold=True,
                        size_hint_y=None,
                        height="40dp",
                        font_size="16sp"
                    )
                    grid.add_widget(lbl)
                
                # صفوف البيانات (3 أيام فقط)
                for i in range(1, 4):
                    # عمود اليوم
                    grid.add_widget(MDLabel(
                        text=f"Jour {i}", 
                        halign="center",
                        size_hint_y=None,
                        height="70dp",
                        font_size="14sp",
                        bold=True
                    ))
                    
                    # باقي الأعمدة (حقول إدخال أطول)
                    for _ in range(3):
                        grid.add_widget(MDTextField(
                            hint_text="",
                            mode="rectangle",
                            fill_color=(1,1,1,1),
                            line_color=(0.3,0.3,0.3,1),
                            size_hint_y=None,
                            height="70dp",
                            font_size="14sp",
                            multiline=False
                        ))
                
                container.add_widget(grid)
                post_card.add_widget(container)
            except Exception as e:
                print(f"خطأ في إنشاء الجدول: {e}")
        
        # تأخير إنشاء الجدول قليلاً للتأكد من جاهزية الـ ids
        Clock.schedule_once(create_table, 0.1)
    
    def select_image(self, target):
        """اختيار صورة من الملفات"""
        try:
            from kivymd.uix.filemanager import MDFileManager
            
            self.file_manager = MDFileManager(
                exit_manager=self.exit_manager,
                select_path=lambda path: self.select_path_and_display(path, target),
            )
            self.file_target = target
            self.file_manager.show('/')
            Window.bind(on_keyboard=self.hook_keyboard)
        except Exception as e:
            print(f"خطأ في فتح مدير الملفات: {e}")
    
    def select_path_and_display(self, path, target):
        """حفظ المسار وعرض الصورة"""
        print(f"Fichier sélectionné pour {target}: {path}")
        self.patient_data[target] = path
        
        # عرض الصورة حسب النوع
        if target == 'irm_ray' and self.current_patient_screen:
            try:
                self.current_patient_screen.ids.irm_image.source = path
                print(f"تم عرض صورة IRM/Rayon X: {path}")
            except Exception as e:
                print(f"خطأ في عرض صورة IRM: {e}")
        
        self.exit_manager()
    
    def select_patient_photo(self):
        """اختيار صورة المريض"""
        try:
            from kivymd.uix.filemanager import MDFileManager
            
            self.file_manager = MDFileManager(
                exit_manager=self.exit_manager,
                select_path=self.select_patient_photo_path,
            )
            self.file_manager.show('/')
            Window.bind(on_keyboard=self.hook_keyboard)
        except Exception as e:
            print(f"خطأ في فتح مدير الملفات: {e}")
    
    def select_patient_photo_path(self, path):
        """تحديد مسار صورة المريض وعرضها"""
        print(f"صورة المريض المحددة: {path}")
        
        # حفظ المسار
        self.patient_data['patient_photo'] = path
        
        # عرض الصورة
        if self.current_patient_screen:
            try:
                self.current_patient_screen.ids.patient_photo.source = path
                print(f"تم عرض صورة المريض: {path}")
            except Exception as e:
                print(f"خطأ في عرض الصورة: {e}")
        
        self.exit_manager()
    
    def exit_manager(self, *args):
        """إغلاق مدير الملفات"""
        if hasattr(self, 'file_manager'):
            self.file_manager.close()
            Window.unbind(on_keyboard=self.hook_keyboard)
    
    def hook_keyboard(self, window, key, *args):
        """معالجة زر الرجوع"""
        if key == 27:  # ESC key
            if hasattr(self, 'file_manager'):
                self.file_manager.close()
            return True
        return False
    
    def save_patient(self):
        """حفظ بيانات المريض"""
        print("Données du patient sauvegardées :", self.patient_data)

# ------------------- تشغيل التطبيق -------------------
if __name__ == "__main__":
    MedicalApp().run()
