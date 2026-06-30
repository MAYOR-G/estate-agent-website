import os
import glob

replacements = {
    "https://image.pollinations.ai/prompt/beautiful%20kensington%20townhouse%20exterior%20warm%20light?width=800&height=500&nologo=true": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/riverside%20penthouse%20london%20balcony%20view?width=800&height=500&nologo=true": "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/classic%20mews%20house%20notting%20hill%20cobblestone?width=800&height=500&nologo=true": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/modern%20canary%20wharf%20apartment%20interior%20bright?width=800&height=500&nologo=true": "https://images.unsplash.com/photo-1600573472591-ee6b68d14c68?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/kensington%20london%20elegant%20historic%20street%20scene%20warm%20light?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1513635269975-59663e0ac1ad?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/canary%20wharf%20london%20modern%20dynamic%20waterfront%20view?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1529655683823-1bb3a11e4fdb?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/shoreditch%20london%20street%20scene%20trendy%20architecture?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1555660855-3c139dc62a1a?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/richmond%20london%20green%20park%20charming%20houses?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1584646098378-0874589d76b1?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/chelsea%20london%20prestigious%20stylish%20townhouses%20flowers?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1533929736458-ca588d08c8be?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/notting%20hill%20london%20colourful%20cultural%20street?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1505051508008-923feaf002aa?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/professional%20property%20management%20agent%20handing%20keys%20well-maintained%20rental%20property?width=1000&height=1250&nologo=true": "https://images.unsplash.com/photo-1556912173-3bb406ef7e77?auto=format&fit=crop&w=1000&q=80",
    "https://image.pollinations.ai/prompt/abstract%20architectural%20interior%20white%20clean%20bright%20light%20shadow?width=1920&height=1080&nologo=true": "https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?auto=format&fit=crop&w=1920&q=80",
    "https://image.pollinations.ai/prompt/professional%20property%20agency%20interior%20warm%20inviting%20team%20working?width=1000&height=1250&nologo=true": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?auto=format&fit=crop&w=1000&q=80",
    "https://image.pollinations.ai/prompt/professional%20female%20real%20estate%20agent%20portrait%20smiling%20warm%20light?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/professional%20male%20real%20estate%20agent%20portrait%20smiling%20warm%20light?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/professional%20asian%20female%20real%20estate%20agent%20portrait%20smiling?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/professional%20male%20real%20estate%20investment%20specialist%20portrait?width=600&height=750&nologo=true": "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=600&q=80",
    "https://image.pollinations.ai/prompt/charming%20family%20home%20exterior%20warm%20daylight?width=800&height=600&nologo=true": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/modern%20apartment%20building%20interior%20living%20room%20bright?width=800&height=600&nologo=true": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/high-end%20penthouse%20interior%20luxury%20city%20view?width=800&height=600&nologo=true": "https://images.unsplash.com/photo-1512918728675-ed5a9ecdebfd?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/professional%20property%20management%20keys%20desk?width=800&height=600&nologo=true": "https://images.unsplash.com/photo-1556912173-3bb406ef7e77?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/modern%20construction%20show%20home%20exterior?width=800&height=600&nologo=true": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/friendly%20real%20estate%20agent%20with%20clipboard%20at%20property?width=800&height=600&nologo=true": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/london%20skyline%20sunset%20warm%20professional?width=800&height=500&nologo=true": "https://images.unsplash.com/photo-1513635269975-59663e0ac1ad?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/modern%20apartment%20balcony%20view%20city%20sunset?width=800&height=500&nologo=true": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/beautiful%20interior%20design%20living%20room%20warm%20lighting?width=800&height=500&nologo=true": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=800&q=80",
    "https://image.pollinations.ai/prompt/warm%20aspirational%20family%20home%20exterior%20golden%20hour%20interior%20lights%20real%20estate?width=2000&height=1000&nologo=true": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=2000&q=80"
}

files = glob.glob('src/components/**/*.tsx', recursive=True)

for filepath in files:
    with open(filepath, 'r') as f:
        content = f.read()
    
    modified = False
    for old, new in replacements.items():
        if old in content:
            content = content.replace(old, new)
            modified = True
            
    if modified:
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Updated {filepath}")

