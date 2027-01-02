class Joshi:
    role = "Student developer"
    focus = 45  # minutes
    rest = 15

    def start(self, project):
        return f"{project} · {self.focus} min"

print(Joshi().start("PrepNest"))
