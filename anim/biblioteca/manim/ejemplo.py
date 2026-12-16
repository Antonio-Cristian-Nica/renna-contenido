"""Ejemplo Manim (estilo 3Blue1Brown) en vertical 1080x1920 con la paleta de Renna.
   uso: manim -qh --resolution 1080,1920 --fps 30 anim/biblioteca/manim/ejemplo.py Foco -o foco.mp4
   (sin LaTeX instalado: usar Text/MarkupText, no MathTex)"""
from manim import *

TEAL, CREMA, NEGRO = "#22B8A7", "#F3E9D7", "#0B0B0A"
config.background_color = NEGRO

class Foco(Scene):
    def construct(self):
        ejes = Axes(x_range=[0, 8, 1], y_range=[0, 10, 2], x_length=8, y_length=6,
                    axis_config={"color": GREY_B, "stroke_width": 3}).shift(UP * 0.5)
        sin = ejes.plot(lambda x: 9 * np.exp(-0.45 * x), color=GREY_B, stroke_width=6)
        con = ejes.plot(lambda x: 2 + 0.9 * x, color=TEAL, stroke_width=8)
        t1 = Text("energía sin plan", font="Geist", color=GREY_B).scale(0.6).next_to(ejes, DOWN)
        t2 = Text("con un plan", font="Geist", weight=BOLD, color=TEAL).scale(0.7).next_to(t1, DOWN)
        self.play(Create(ejes), run_time=1.2)
        self.play(Create(sin), FadeIn(t1, shift=UP * 0.3), run_time=1.6)
        self.play(TransformFromCopy(sin, con), FadeIn(t2, shift=UP * 0.3), run_time=1.8, rate_func=smooth)
        self.wait(1)
