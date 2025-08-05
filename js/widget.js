app.registerExtension({
    name: "RendArt.Nodes",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name === "RendArtNode") {
            // Custom styling
            nodeData.color = "#2C3E50";
            nodeData.background = "#1A2530";
            nodeData.title_mode = "custom";
            nodeData.title = "🛠️ RendArt Pro";
            
            // Enhanced input naming
            nodeData.input.required.subject_weight = {
                "type": "FLOAT",
                "default": 1.8,
                "min": 0.5,
                "max": 3.0,
                "step": 0.1,
                "displayName": "⚖️ Subject Weight"
            };
        }
    },
    
    async loadedGraphNode(node) {
        if (node.type === "RendArtNode") {
            // Create material preview visualization
            const canvas = document.createElement("canvas");
            canvas.width = 80;
            canvas.height = 80;
            canvas.style.position = "absolute";
            canvas.style.right = "5px";
            canvas.style.bottom = "5px";
            node.addDOMWidget("material-preview", canvas);
            
            const ctx = canvas.getContext("2d");
            
            const drawMaterialPreview = () => {
                const material = node.widgets.find(w => w.name === "material_preset")?.value || "PBR Metallic";
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                
                // Draw material based on selection
                if (material.includes("Metal")) {
                    // Metallic material
                    const gradient = ctx.createRadialGradient(40, 40, 10, 40, 40, 40);
                    gradient.addColorStop(0, "#C0C0C0");
                    gradient.addColorStop(1, "#808080");
                    ctx.fillStyle = gradient;
                    ctx.fillRect(10, 10, 60, 60);
                    
                    // Add highlights
                    ctx.fillStyle = "rgba(255, 255, 255, 0.7)";
                    ctx.beginPath();
                    ctx.arc(50, 30, 8, 0, Math.PI * 2);
                    ctx.fill();
                }
                else if (material.includes("Wood")) {
                    // Wood material
                    ctx.fillStyle = "#8B4513";
                    ctx.fillRect(10, 10, 60, 60);
                    
                    // Wood grain
                    ctx.strokeStyle = "#5D2906";
                    ctx.lineWidth = 1;
                    for (let i = 0; i < 8; i++) {
                        const y = 15 + i * 8;
                        ctx.beginPath();
                        ctx.moveTo(15, y);
                        ctx.bezierCurveTo(30, y-3, 40, y+3, 65, y);
                        ctx.stroke();
                    }
                }
                else if (material.includes("Glass")) {
                    // Glass material
                    ctx.fillStyle = "rgba(173, 216, 230, 0.5)";
                    ctx.fillRect(10, 10, 60, 60);
                    
                    // Glass reflections
                    ctx.strokeStyle = "rgba(255, 255, 255, 0.8)";
                    ctx.lineWidth = 2;
                    ctx.beginPath();
                    ctx.moveTo(15, 15);
                    ctx.lineTo(35, 35);
                    ctx.stroke();
                    
                    ctx.beginPath();
                    ctx.moveTo(60, 20);
                    ctx.lineTo(45, 45);
                    ctx.stroke();
                }
                else if (material.includes("Fabric")) {
                    // Fabric material
                    ctx.fillStyle = "#A0522D";
                    ctx.fillRect(10, 10, 60, 60);
                    
                    // Fabric texture
                    ctx.strokeStyle = "#804000";
                    ctx.lineWidth = 1;
                    for (let i = 0; i < 6; i++) {
                        for (let j = 0; j < 6; j++) {
                            ctx.strokeRect(12 + i*10, 12 + j*10, 8, 8);
                        }
                    }
                }
            };
            
            // Update on material changes
            node.on("widget-change", (widget) => {
                if (widget.name === "material_preset") {
                    drawMaterialPreview();
                }
            });
            
            drawMaterialPreview();
        }
    }
});

// Add custom category
app.registerExtension({
    name: "RendArt.Category",
    init(app) {
        const category = {
            name: "RendArt",
            icon: "box",
            color: "#2C3E50",
            fontColor: "#FFFFFF"
        };
        app.graph.categories.push(category);
    }
});