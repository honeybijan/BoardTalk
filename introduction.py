from manim import *  # or: from manimlib import *

from manim_slides import Slide


class Introduction(Slide):
    def slide_break(self):
        self.wait(.1)
        self.next_slide()

    def highlight_object(self, obj):
        obj.generate_target()
        obj.target.scale(1.1)
        self.play(MoveToTarget(obj))
        self.slide_break()
        obj.generate_target()
        obj.target.scale(1/1.1)
        self.play(MoveToTarget(obj))

    def my_background(self, title):
        williams = ImageMobject("Campuses/Williams.jpg")
        cambridge = ImageMobject("Campuses/Cambridge.jpg")
        caltech = ImageMobject("Campuses/Caltech.jpg")
        berkeley = ImageMobject("Campuses/Berkeley.jpg")
        tubingen = ImageMobject("Campuses/Tuebingen.jpg")
        mit = ImageMobject("Campuses/MIT.jpg")
        campuses = Group(williams, cambridge, caltech, berkeley, tubingen, mit).arrange_in_grid(2, 3, buff=SMALL_BUFF).scale(.7).center()
        dartmouth = ImageMobject("Campuses/dartmouth.jpg").center()
        all_camps = Group(campuses, dartmouth).next_to(title, DOWN, buff=.5)
        ## Campuses
        for campus in campuses:
            self.play(FadeIn(campus))
            self.slide_break()

        self.play(FadeIn(dartmouth))
        self.slide_break()
        return Group(campuses, dartmouth)

    def construct(self):
        big_radius = 2.7
        small_radius = 1.5
        smallest_radius = .5
        outer_circle = Circle(radius=big_radius + .3).center()
        inner_circle = Circle(radius=small_radius).center()
        subcircles = [Circle(radius=smallest_radius).move_to(inner_circle.point_at_angle(PI/2 + (2 * PI * i / 3))) for i in range(3)]

        color_pallette1 = [RED_B, YELLOW_B, BLUE_B]
        
        people = [SVGMobject("SVGs/person.svg", height=.5, fill_color = c).move_to(subcircles[0].point_at_angle(PI/2 + (2 * PI * i / 3))) for i,c in enumerate(color_pallette1)]
        ideas = [SVGMobject("SVGs/brain.svg", height=.5, fill_color = c).move_to(subcircles[2].point_at_angle(PI/2 + (2 * PI * i / 3))) for i,c in enumerate(color_pallette1)]

        dna = SVGMobject("SVGs/dna.svg", height = .5, fill_color = color_pallette1[0]).move_to(subcircles[1].point_at_angle(PI/2))
        microscope = SVGMobject("SVGs/microscope.svg", height=.5, fill_color = color_pallette1[1]).move_to(subcircles[1].point_at_angle(PI/2 + 2 * PI/3))
        notepad = SVGMobject("SVGs/notepad.svg", height=.5, fill_color = color_pallette1[2]).move_to(subcircles[1].point_at_angle(PI/2 + 4 * PI/3))
        modalities_group = VGroup(*[dna, microscope, notepad]).arrange(RIGHT, buff =.1)

        people_group = VGroup(*people).arrange(RIGHT, buff=.1)
        ideas_group = VGroup(*ideas).arrange(RIGHT, buff=.1)
        types = VGroup(*people, *ideas, *modalities_group).arrange_in_grid(3, 3, buff =.2)

        people_label = Text("Population Heterogeneity").scale(.4).next_to(people_group, DOWN)
        ideas_label = Text("Labeling Disagreement").scale(.4).next_to(ideas_group, DOWN)
        modality_label = Text("Multi-Modality").scale(.4).next_to(modalities_group, DOWN)

        pops = VGroup(people_group, people_label)
        labels = VGroup(ideas_group, ideas_label)
        mods = VGroup(modalities_group, modality_label)
        topics = VGroup(pops, mods, labels).arrange(DOWN, buff = .5)


        biologist = SVGMobject("SVGs/biologist.svg", height = 1, fill_color = WHITE)
        lightbulb = SVGMobject("SVGs/lightbulb.svg", height = 1, fill_color = WHITE)
        gear = SVGMobject("SVGs/gear.svg", height = 1, fill_color = WHITE)
        practice_to_theory = Arc(radius = big_radius, start_angle=125*DEGREES, angle=-70*DEGREES).add_tip(ArrowTriangleFilledTip(length=.2, width=.15, color=WHITE))
        theory_to_implementation  = Arc(radius = big_radius, start_angle=5*DEGREES, angle=-70*DEGREES).add_tip(ArrowTriangleFilledTip(length=.2, width=.15, color=WHITE))
        implementation_to_practice = Arc(radius = big_radius, start_angle=245*DEGREES, angle=-70*DEGREES).add_tip(ArrowTriangleFilledTip(length=.2, width=.15, color=WHITE))
        arrows = VGroup(practice_to_theory, theory_to_implementation, implementation_to_practice)
        application_label = Text("Application").scale(.5).next_to(biologist, DOWN)
        theory_label = Text("Theory").scale(.5).next_to(lightbulb, DOWN)
        imp_label = Text("Implementation").scale(.5).next_to(gear, DOWN)
        application = VGroup(biologist, application_label).move_to(outer_circle.point_at_angle(150*DEGREES))
        theory = VGroup(lightbulb, theory_label).move_to(outer_circle.point_at_angle(30*DEGREES))
        implement = VGroup(gear, imp_label).move_to(outer_circle.point_at_angle(270*DEGREES))
        process = VGroup([application, theory, implement, arrows])
        full_graphic = VGroup(process, topics).shift(.5 * UP).scale(.8).center()
        title = Text("Towards Causality-Informed Data Fusion").to_edge(UP)
        me = Text("Bijan Mazaheri").scale(.8).next_to(title, DOWN)
        full_graphic.next_to(me, DOWN)
        self.add(full_graphic, title, me)
        self.slide_break()

        # Journey
        old_title = title
        title = Text("My Background").to_edge(UP)
        self.play(TransformMatchingShapes(old_title, title), FadeOut(VGroup(full_graphic, me)))
        self.slide_break()
        leftover = self.my_background(title)

        # Big Data slide
        old_title = title
        title = Text("The Age of Big Data").to_edge(UP)
        self.play(TransformMatchingShapes(old_title, title), FadeOut(leftover))
        self.slide_break()
        need_more_data = ImageMobject("need_more_data.png").scale_to_fit_height(4).to_edge(RIGHT)
        nmd_source = Text("Source: Jesse Moore, Towards Data Science").scale(.2).next_to(need_more_data, DOWN)
        data_growing = ImageMobject("data-growth.png").scale_to_fit_height(4).to_edge(LEFT)
        dg_source = Text("Source: statista.com").scale(.2).next_to(data_growing, DOWN)
        nmd = Group(need_more_data, nmd_source)
        dg = Group(data_growing, dg_source)
        graphs = Group(nmd, dg).next_to(title, DOWN)
        self.play(FadeIn(graphs))
        self.slide_break()
        question = Text("Is more data always better?").next_to(graphs, DOWN, buff = 1)
        self.play(Write(question))
        self.slide_break()

        # Simpsons Paradox

        Flag_USA = ImageMobject("Flags/usa.png").get_pixel_array() #320 x 160
        Flag_Austrailia = ImageMobject("Flags/aus.png").get_pixel_array()

        old_title = title
        title = Text("Simpson's Paradox").to_edge(UP)
        self.play(TransformMatchingShapes(old_title, title), FadeOut(graphs), FadeOut(question))
        self.slide_break()
        axes = Axes(
            x_range=[0, 8, 1],
            y_range=[0, 6, 1],
            x_length=8,
            y_length=5,
            axis_config={"color": WHITE, "include_numbers": False},
            tips=False,
        ).next_to(title, DOWN, buff=1)
        sunscreen = Text("Sunscreen").scale(.7).next_to(axes, DOWN)
        skincancer = Text("Skin Cancer").scale(.7).rotate(PI/2).next_to(axes, LEFT)
        self.play(Create(axes), FadeIn(sunscreen), FadeIn(skincancer))
        self.slide_break()

        cloud_mean = [2, 2]  # Center of the second Gaussian
        cloud_cov = [[.5, -.4], [-.4, .5]]  # Negative correlation

        # Sample 50 points from each Gaussian distribution
        np.random.seed(42)
        cloud_of_points = np.random.multivariate_normal(cloud_mean, cloud_cov, 200)

        # Plot the points from the first Gaussian (positive correlation, blue points)
        usa_pts = []
        for point in cloud_of_points:
            scaler = 60
            pixel_x = int((point[0] - cloud_mean[0])*scaler*2 + 160)
            pixel_y = int((point[1] - cloud_mean[1])*scaler + 84)
            pixel_x = max(pixel_x, 0)
            pixel_x = min(pixel_x, 319)
            pixel_y = max(pixel_y, 0)
            pixel_y = min(pixel_y, 168)
            pixel_y = 168-pixel_y
            usa_pts.append(Dot(axes.coords_to_point(point[0], point[1]), color=ManimColor(Flag_USA[pixel_y][pixel_x]), radius=0.05))

        usa_points = VGroup(*usa_pts)
        
        self.play(LaggedStart(*[FadeIn(pt) for pt in usa_points]), run_time=2)
        self.slide_break()

        cloud_mean = [5, 5]  # Center of the second Gaussian
        cloud_cov = [[.5, -.4], [-.4, .5]]  # Negative correlation

        # Sample 50 points from each Gaussian distribution
        np.random.seed(42)
        cloud_of_points = np.random.multivariate_normal(cloud_mean, cloud_cov, 200)

        # Plot the points from the first Gaussian (positive correlation, blue points)
        aus_pts = []
        for point in cloud_of_points:
            scaler = 60
            pixel_x = int((point[0] - cloud_mean[0])*scaler*2 + 160)
            pixel_y = int((point[1] - cloud_mean[1])*scaler + 84)
            pixel_x = max(pixel_x, 0)
            pixel_x = min(pixel_x, 319)
            pixel_y = max(pixel_y, 0)
            pixel_y = min(pixel_y, 159)
            pixel_y = 159-pixel_y
            aus_pts.append(Dot(axes.coords_to_point(point[0], point[1]), color=ManimColor(Flag_Austrailia[pixel_y][pixel_x]), radius=0.05))

        aus_points = VGroup(*aus_pts)
        
        self.play(LaggedStart(*[FadeIn(pt) for pt in aus_points]), run_time=2)
        self.slide_break()
        graph = axes.plot(lambda x: x, x_range=[0.001, 7], use_smoothing=False)
        self.play(Write(graph))
        self.slide_break()

        # Bring back graphic
        simp_graph = VGroup(axes, aus_points, usa_points, graph, skincancer, sunscreen)
        old_title = title
        title = Text("From Recipe-Books to Chefs").to_edge(UP)
        self.play(TransformMatchingShapes(old_title, title), FadeOut(simp_graph))
        recipe_book = ImageMobject("SVGs/cookbook.png", invert=True).scale_to_fit_height(3)
        arrow = Arrow(start = LEFT, end = RIGHT).next_to(recipe_book, RIGHT)
        cooking = ImageMobject("SVGs/cooking.png", invert=True).scale_to_fit_height(3).next_to(arrow, RIGHT)
        diagram = Group(recipe_book, arrow, cooking).center().next_to(title, DOWN, buff = 2)
        for d in diagram:
            self.play(FadeIn(d))
            self.slide_break()
        
        # Bring back graphic
        old_title = title
        title = Text("Towards Causality-Informed Data Fusion").to_edge(UP)
        self.play(TransformMatchingShapes(old_title, title), FadeOut(diagram))
        self.slide_break()

        def get_arcs(list_of_items, cent, steps):
            start_ang = 3 * PI / 2
            arcs = [Arc(radius = 2.5, start_angle=start_ang - (i * (2 * PI / 3)), angle= 2 * PI * steps / 3, arc_center = cent) for i in range(3)]
            for item, arc in zip(list_of_items, arcs):
                yield MoveAlongPath(item, arc)

        full_graphic.next_to(title, DOWN, buff = 1)
        self.play(FadeIn(full_graphic))

        for obj in topics:
            self.highlight_object(obj)

        self.play(Rotate(arrows, -4 * PI / 3, about_point=arrows.get_center_of_mass()), *list(get_arcs([implement, application, theory], arrows.get_center_of_mass(), -2)))
        self.highlight_object(application)
        self.play(Rotate(arrows, 2 * PI / 3, about_point=arrows.get_center_of_mass()), *list(get_arcs([application, theory, implement], arrows.get_center_of_mass(), 1)))
        self.highlight_object(theory)
        self.play(Rotate(arrows, 2 * PI / 3, about_point=arrows.get_center_of_mass()), *list(get_arcs([theory, implement, application], arrows.get_center_of_mass(), 1)))
        self.highlight_object(implement)

        website = Text("https://bijanmazaheri.com/").scale(.5).to_edge(DOWN)
        full_graphic.generate_target()
        full_graphic.target.shift(.5 * UP)
        self.play(MoveToTarget(full_graphic))
        self.play(FadeIn(website))
        self.slide_break()