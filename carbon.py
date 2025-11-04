class minCarbon:

    def __init__(self,codigoCarbon,categoriaCarbon,ubicacionRegiones,produccionAnualTon):
        self.codigoCarbon = codigoCarbon
        self.categoriaCarbon = categoriaCarbon
        self.ubicacionRegiones = ubicacionRegiones
        self.produccionAnualTon = produccionAnualTon

    def to_json(self):
        return self.__dict__
