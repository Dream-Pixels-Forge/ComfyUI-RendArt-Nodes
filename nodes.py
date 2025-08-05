import comfy
import random


class RendArtUltimateNode:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                # Render Type Presets
                "render_type": (["Architecture", "Automotive", "Product Design", "Game Character", "Cosmetics", "Footwear", "Jewelry", "Electronics", "Furniture", "Fashion", "Food Photography"], {"default": "Product Design"}),
                "enable_preset": ("BOOLEAN", {"default": True}),

                # Core Elements
                "core_subject": ("STRING", {"multiline": True, "default": "modern product"}),
                "subject_weight": ("FLOAT", {"default": 1.8, "min": 0.5, "max": 3.0, "step": 0.1}),
                "environment": ("STRING", {"multiline": True, "default": "studio environment"}),
                "environment_weight": ("FLOAT", {"default": 1.5, "min": 0.5, "max": 3.0, "step": 0.1}),

                # 3D Engine & Quality
                "render_engine": (["Cycles", "Octane", "Redshift", "Arnold", "V-Ray", "Corona", "KeyShot", "Unreal Engine"], {"default": "Octane"}),
                "render_quality": (["Preview", "Production", "Final Render", "Ultra Quality"], {"default": "Final Render"}),
                "samples": ("INT", {"default": 512, "min": 64, "max": 4096, "step": 64}),

                # Specialized Lighting
                "lighting_setup": (["Studio HDRI", "Three-Point", "Natural Daylight", "Dramatic", "Product Showcase", "Automotive Studio", "Jewelry Macro", "Fashion Portrait", "Architectural Exterior", "Gaming Cinematic", "Food Styling", "Window Light"], {"default": "Studio HDRI"}),
                "hdri_rotation": ("FLOAT", {"default": 0.0, "min": 0.0, "max": 360.0, "step": 15.0}),
                "light_temperature": ("INT", {"default": 6500, "min": 2700, "max": 10000, "step": 100}),

                # Advanced Materials
                "material_preset": (["PBR Metallic", "Car Paint", "Chrome", "Matte Plastic", "Glass", "Fabric", "Leather", "Wood", "Ceramic", "Skin", "Hair", "Cosmetic", "Food Surface", "Liquid"], {"default": "PBR Metallic"}),
                "material_details": ("STRING", {"multiline": True, "default": "realistic surface properties"}),
                "subsurface_scattering": ("BOOLEAN", {"default": False}),

                # Camera & Composition
                "camera_angle": (["Hero Shot", "Detail Macro", "Environmental", "Low Angle", "High Angle", "Isometric", "Cutaway", "Exploded View"], {"default": "Hero Shot"}),
                "focal_length": (["14mm Ultra-Wide", "24mm Wide", "35mm Standard", "50mm Portrait", "85mm Telephoto", "100mm Macro", "200mm Super-Tele"], {"default": "50mm Portrait"}),
                "depth_of_field": (["None", "Shallow f/1.4", "Medium f/2.8", "Deep f/8", "Infinite f/16"], {"default": "Medium f/2.8"}),
                "composition_rule": (["Rule of Thirds", "Golden Ratio", "Centered", "Leading Lines", "Symmetrical", "Dynamic Diagonal"], {"default": "Rule of Thirds"}),

                # Environment & Stage
                "stage_type": (["Infinity Curve", "Pedestal", "Floating", "Contextual", "Turntable", "Lifestyle", "Showroom", "Outdoor", "Dining Table", "Kitchen Counter", "Rustic Board"], {"default": "Infinity Curve"}),
                "background_style": (["Pure White", "Gradient", "HDRI", "Textured", "Transparent", "Black Void", "Custom Color", "Ornate Pattern", "Marble Texture", "Wood Grain", "Fabric Backdrop"], {"default": "Pure White"}),
                "atmosphere_fx": (["None", "Volumetric Fog", "Dust Particles", "Lens Flare", "Bokeh", "God Rays"], {"default": "None"}),

                # Technical Precision
                "geometry_detail": (["Low-Poly", "Medium", "High-Poly", "SubD Level 2", "SubD Level 3", "Micro-Detail"], {"default": "High-Poly"}),
                "texture_resolution": (["1K", "2K", "4K", "8K", "16K"], {"default": "4K"}),
                "displacement_maps": ("BOOLEAN", {"default": False}),
                "normal_maps": ("BOOLEAN", {"default": True}),

                # Post-Processing
                "color_grading": (["None", "Commercial", "Cinematic", "High Fashion", "Automotive", "Product Catalog", "Food Magazine", "Warm Cozy", "Fresh & Clean"], {"default": "Commercial"}),
                "bloom_intensity": ("FLOAT", {"default": 0.1, "min": 0.0, "max": 1.0, "step": 0.05}),
                "chromatic_aberration": ("FLOAT", {"default": 0.0, "min": 0.0, "max": 0.1, "step": 0.01}),

                # Advanced Controls
                "realism_level": ("FLOAT", {"default": 2.5, "min": 1.0, "max": 3.0, "step": 0.1}),
                "detail_enhancement": ("FLOAT", {"default": 1.2, "min": 0.8, "max": 2.0, "step": 0.1}),
                "imperfection_level": ("FLOAT", {"default": 0.1, "min": 0.0, "max": 0.5, "step": 0.05}),
                "brand_style": ("STRING", {"default": "premium commercial photography"}),

                # New Advanced Features
                "seasonal_theme": (["None", "Spring Fresh", "Summer Bright", "Autumn Warm", "Winter Cozy", "Holiday Festive"], {"default": "None"}),
                "prop_styling": (["Minimal", "Abundant", "Artistic", "Lifestyle", "Editorial", "Rustic", "Modern", "Vintage"], {"default": "Minimal"}),
                "texture_emphasis": ("FLOAT", {"default": 1.0, "min": 0.5, "max": 2.0, "step": 0.1}),
                "steam_effects": ("BOOLEAN", {"default": False}),
                "garnish_details": ("BOOLEAN", {"default": False}),

                # Formula Override
                "custom_formula": ("STRING", {"multiline": True, "default": "Enter custom prompt formula here to override generated output..."}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("positive", "negative")
    FUNCTION = "generate"
    CATEGORY = "RendArt"

    def get_preset_config(self, render_type):
        presets = {
            "Architecture": {
                "subject_default": "modern architectural building",
                "environment_default": "urban landscape with natural lighting",
                "lighting": "Architectural Exterior",
                "camera": "Environmental",
                "stage": "Contextual",
                "materials": ["concrete", "glass", "steel", "natural stone"],
                "negatives": "unrealistic proportions, impossible geometry, floating elements, bad perspective, distorted architecture, cartoon style"
            },
            "Automotive": {
                "subject_default": "luxury sports car",
                "environment_default": "professional automotive studio",
                "lighting": "Automotive Studio",
                "camera": "Hero Shot",
                "stage": "Showroom",
                "materials": ["car paint", "chrome", "carbon fiber", "leather interior"],
                "negatives": "deformed car body, wrong proportions, floating wheels, bad reflections, toy-like appearance, unrealistic materials"
            },
            "Product Design": {
                "subject_default": "premium consumer product",
                "environment_default": "clean studio setup",
                "lighting": "Product Showcase",
                "camera": "Hero Shot",
                "stage": "Infinity Curve",
                "materials": ["brushed aluminum", "matte plastic", "tempered glass"],
                "negatives": "cheap appearance, poor materials, bad proportions, unrealistic textures, amateur lighting"
            },
            "Game Character": {
                "subject_default": "detailed game character",
                "environment_default": "cinematic game environment",
                "lighting": "Gaming Cinematic",
                "camera": "Hero Shot",
                "stage": "Contextual",
                "materials": ["realistic skin", "fabric", "metal armor", "leather"],
                "negatives": "uncanny valley, bad anatomy, floating limbs, unrealistic proportions, low-poly appearance, texture stretching"
            },
            "Cosmetics": {
                "subject_default": "luxury cosmetic product",
                "environment_default": "elegant beauty studio",
                "lighting": "Product Showcase",
                "camera": "Detail Macro",
                "stage": "Pedestal",
                "materials": ["glossy packaging", "metallic accents", "glass containers"],
                "negatives": "cheap packaging, poor surface quality, unrealistic colors, bad reflections, amateur presentation"
            },
            "Footwear": {
                "subject_default": "designer athletic shoe",
                "environment_default": "modern retail display",
                "lighting": "Product Showcase",
                "camera": "Hero Shot",
                "stage": "Pedestal",
                "materials": ["premium leather", "mesh fabric", "rubber sole", "metallic details"],
                "negatives": "deformed shoe shape, unrealistic materials, poor stitching, bad proportions, cheap appearance"
            },
            "Jewelry": {
                "subject_default": "luxury jewelry piece",
                "environment_default": "high-end jewelry studio",
                "lighting": "Jewelry Macro",
                "camera": "Detail Macro",
                "stage": "Floating",
                "materials": ["polished gold", "brilliant diamonds", "precious stones"],
                "negatives": "fake gems, poor metal finish, unrealistic sparkle, bad reflections, cheap appearance"
            },
            "Electronics": {
                "subject_default": "modern electronic device",
                "environment_default": "tech product studio",
                "lighting": "Product Showcase",
                "camera": "Hero Shot",
                "stage": "Infinity Curve",
                "materials": ["anodized aluminum", "gorilla glass", "soft-touch plastic"],
                "negatives": "outdated design, poor build quality, unrealistic screens, bad materials, amateur presentation"
            },
            "Furniture": {
                "subject_default": "designer furniture piece",
                "environment_default": "modern interior showroom",
                "lighting": "Three-Point",
                "camera": "Environmental",
                "stage": "Lifestyle",
                "materials": ["solid wood", "premium fabric", "brushed metal", "tempered glass"],
                "negatives": "poor craftsmanship, unrealistic wood grain, bad proportions, cheap materials, unstable appearance"
            },
            "Fashion": {
                "subject_default": "high-fashion garment",
                "environment_default": "fashion photography studio",
                "lighting": "Fashion Portrait",
                "camera": "Hero Shot",
                "stage": "Lifestyle",
                "materials": ["luxury fabric", "silk", "cashmere", "leather accents"],
                "negatives": "poor fabric simulation, unrealistic draping, bad fit, cheap materials, amateur styling"
            },
            "Food Photography": {
                "subject_default": "gourmet dish presentation",
                "environment_default": "elegant dining setup with ornate background",
                "lighting": "Food Styling",
                "camera": "Detail Macro",
                "stage": "Dining Table",
                "materials": ["fresh ingredients", "glossy sauces", "crispy textures", "steam effects"],
                "negatives": "unappetizing, artificial colors, poor plating, messy presentation, overcooked, undercooked, wilted garnish, bad lighting"
            }
        }
        return presets.get(render_type, presets["Product Design"])

    def generate(self, render_type, enable_preset, core_subject, subject_weight, environment, environment_weight,
                 render_engine, render_quality, samples, lighting_setup, hdri_rotation, light_temperature,
                 material_preset, material_details, subsurface_scattering, camera_angle, focal_length,
                 depth_of_field, composition_rule, stage_type, background_style, atmosphere_fx,
                 geometry_detail, texture_resolution, displacement_maps, normal_maps,
                 color_grading, bloom_intensity, chromatic_aberration, realism_level,
                 detail_enhancement, imperfection_level, brand_style, seasonal_theme, prop_styling,
                 texture_emphasis, steam_effects, garnish_details, custom_formula):

        # Apply preset if enabled
        preset = self.get_preset_config(render_type) if enable_preset else None

        # Use preset defaults if subject/environment are default
        if enable_preset and preset:
            if core_subject == "modern product":
                core_subject = preset["subject_default"]
            if environment == "studio environment":
                environment = preset["environment_default"]

        # Build comprehensive positive prompt
        positive_parts = [
            f"({core_subject}:{subject_weight:.1f})",
            f"({environment}:{environment_weight:.1f})",
            f"{render_engine} render engine",
            f"{render_quality} quality",
            f"{samples} samples",
            f"{lighting_setup} lighting setup",
            f"{light_temperature}K color temperature"
        ]

        # Add HDRI rotation if not zero
        if hdri_rotation > 0:
            positive_parts.append(f"HDRI rotated {hdri_rotation} degrees")

        # Material and surface details
        material_part = f"{material_preset} material: {material_details}"
        if subsurface_scattering:
            material_part += ", subsurface scattering"
        positive_parts.append(material_part)

        # Camera and composition
        positive_parts.extend([
            f"{camera_angle} camera angle",
            f"{focal_length} focal length",
            f"{depth_of_field} depth of field",
            f"{composition_rule} composition"
        ])

        # Stage and environment
        positive_parts.extend([
            f"{stage_type} stage setup",
            f"{background_style} background"
        ])

        # Atmosphere effects
        if atmosphere_fx != "None":
            positive_parts.append(f"{atmosphere_fx} atmospheric effects")

        # Technical details
        tech_parts = [f"{geometry_detail} geometry",
                      f"{texture_resolution} textures"]
        if displacement_maps:
            tech_parts.append("displacement mapping")
        if normal_maps:
            tech_parts.append("normal mapping")
        positive_parts.extend(tech_parts)

        # Post-processing
        if color_grading != "None":
            positive_parts.append(f"{color_grading} color grading")
        if bloom_intensity > 0:
            positive_parts.append(f"bloom effect:{bloom_intensity:.2f}")
        if chromatic_aberration > 0:
            positive_parts.append(
                f"chromatic aberration:{chromatic_aberration:.2f}")

        # Quality enhancers
        positive_parts.extend([
            f"photorealistic:{realism_level:.1f}",
            f"high detail:{detail_enhancement:.1f}",
            "professional photography",
            "commercial quality"
        ])

        # Brand style
        if brand_style:
            positive_parts.append(f"{brand_style} aesthetic")

        # Seasonal theming
        if seasonal_theme != "None":
            seasonal_elements = {
                "Spring Fresh": "bright natural colors, fresh flowers, light airy feel",
                "Summer Bright": "vibrant colors, sunny atmosphere, tropical elements",
                "Autumn Warm": "warm golden tones, rustic textures, cozy atmosphere",
                "Winter Cozy": "soft lighting, warm textures, intimate setting",
                "Holiday Festive": "festive decorations, rich colors, celebratory mood"
            }
            positive_parts.append(seasonal_elements[seasonal_theme])

        # Prop styling
        if prop_styling != "Minimal":
            styling_elements = {
                "Abundant": "rich prop styling, layered composition, detailed accessories",
                "Artistic": "creative arrangement, artistic props, unique styling",
                "Lifestyle": "natural lifestyle props, contextual elements",
                "Editorial": "magazine-quality styling, professional arrangement",
                "Rustic": "natural wood, vintage props, organic textures",
                "Modern": "clean lines, contemporary props, minimalist elegance",
                "Vintage": "antique props, classic styling, nostalgic elements"
            }
            positive_parts.append(styling_elements[prop_styling])

        # Texture emphasis
        if texture_emphasis != 1.0:
            positive_parts.append(
                f"enhanced surface textures:{texture_emphasis:.1f}")

        # Food-specific effects
        if steam_effects:
            positive_parts.append(
                "realistic steam effects, hot food presentation")
        if garnish_details:
            positive_parts.append(
                "detailed garnish, fresh herbs, artistic plating")

        # Add controlled imperfections
        if imperfection_level > 0:
            imperfections = [
                "subtle surface wear",
                "natural aging",
                "micro-scratches",
                "dust particles",
                "fingerprint traces"
            ]
            chosen_imperfection = random.choice(imperfections)
            positive_parts.append(
                f"({chosen_imperfection}:{imperfection_level:.2f})")

        positive = ", ".join(positive_parts)

        # Build specialized negative prompt
        base_negatives = [
            "low quality", "blurry", "deformed", "distorted", "amateur",
            "2D", "painting", "drawing", "illustration", "cartoon", "sketch",
            "CGI artifacts", "render noise", "fireflies", "light leaks",
            "polygon stretching", "UV seams", "texture stretching",
            "floating geometry", "intersecting meshes", "z-fighting",
            "unrealistic lighting", "flat shading", "bad topology",
            "compression artifacts", "pixelated", "jagged edges"
        ]

        # Add render-type specific negatives
        if enable_preset and preset:
            base_negatives.append(preset["negatives"])

        # Food photography specific negatives
        if render_type == "Food Photography":
            food_negatives = [
                "plastic food", "fake ingredients", "poor plating", "unnatural colors",
                "overprocessed", "stale appearance", "bad composition", "harsh shadows",
                "unappetizing", "artificial shine", "wilted vegetables", "burnt edges"
            ]
            base_negatives.extend(food_negatives)

        # Quality-specific negatives
        if render_quality == "Preview":
            base_negatives.extend(
                ["low sample count", "noisy render", "incomplete convergence"])

        # Engine-specific negatives
        engine_negatives = {
            "Cycles": ["fireflies", "light paths noise"],
            "Octane": ["kernel noise", "PMC artifacts"],
            "Redshift": ["GI flickering", "light cache artifacts"],
            "Arnold": ["adaptive sampling noise"],
            "V-Ray": ["light cache blotches", "irradiance map artifacts"]
        }
        if render_engine in engine_negatives:
            base_negatives.extend(engine_negatives[render_engine])

        negative = ", ".join(base_negatives)

        # Check for custom formula override
        if custom_formula and custom_formula.strip() != "Enter custom prompt formula here to override generated output...":
            return (custom_formula.strip(), negative)

        return (positive, negative)

# Legacy node for backward compatibility


class RendArtNode(RendArtUltimateNode):
    pass


NODE_CLASS_MAPPINGS = {
    "RendArtUltimateNode": RendArtUltimateNode,
    "RendArtNode": RendArtNode
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "RendArtUltimateNode": "🎯 RendArt Ultimate",
    "RendArtNode": "🛠️ RendArt Pro (Legacy)"
}
