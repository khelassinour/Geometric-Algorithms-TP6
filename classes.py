import math
import random

class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def genererPointAleatoire(self, borneX, borneY):
        self.x = random.uniform(50, borneX - 50)
        self.y = random.uniform(50, borneY - 50)

    def distanceEuclidienne(self, p):
        return math.sqrt((self.x - p.x)**2 + (self.y - p.y)**2)

    def __lt__(self, other):
        if self.y == other.y:
            return self.x < other.x
        return self.y < other.y



class Vecteur:
    def __init__(self, p0, p1):
        self.p0 = p0
        self.p1 = p1

    def determinant(self, v):
        return (self.p1.x - self.p0.x) * (v.p1.y - v.p0.y) - \
               (self.p1.y - self.p0.y) * (v.p1.x - v.p0.x)

class NuagePoints:
    def __init__(self, points=None):
        self.points = points if points else []

    def genereNuagePointAlea(self, nbPoints, borneX, borneY):
        for _ in range(nbPoints):
            p = Point()
            p.genererPointAleatoire(borneX, borneY)
            self.points.append(p)



class Polygone:
    def __init__(self, nuage):
        self.sommets = nuage.points

    def graham_scan(self):
        if len(self.sommets) < 3: return self.sommets
        
        # lowest y 
        pivot = min(self.sommets)
       
        def get_angle(p):
            return math.atan2(p.y - pivot.y, p.x - pivot.x)
        
        sorted_points = sorted(self.sommets, key=lambda p: (get_angle(p), pivot.distanceEuclidienne(p)))
        
        # Process Hull
        hull = []
        for p in sorted_points:
            while len(hull) >= 2:
                v1 = Vecteur(hull[-2], hull[-1])
                v2 = Vecteur(hull[-1], p)
                if v1.determinant(v2) <= 0:
                    hull.pop()
                else:
                    break
            hull.append(p)
        return hull

    def genererPostscript(self, filename="EnveloppeConvexe.ps"):
        hull = self.graham_scan()
        with open(filename, "w") as f:
            f.write("%!PS-Adobe-3.0\n")
            
            # points
            for p in self.sommets:
                f.write(f"{p.x} {p.y} 2 0 360 arc\n0 setgray\nfill\nstroke\n")
            
            # boundary
            if len(hull) > 2:
                f.write("2 setlinewidth\n0.5 setgray\n")
                f.write(f"{hull[0].x} {hull[0].y} moveto\n")
                for p in hull[1:]:
                    f.write(f"{p.x} {p.y} lineto\n")
                f.write("closepath\nstroke\n")
        print(f"File {filename} created.")

if __name__ == "__main__":
    nuage = NuagePoints()
    nuage.genereNuagePointAlea(25, 500, 500)
    poly = Polygone(nuage)
    poly.genererPostscript("Resultat_Final.ps")