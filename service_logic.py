def perlu_gejala(jenis_hama):
    if jenis_hama == "Rayap":
        return False

    return True


def perlu_nama_hama(jenis_hama):
    return jenis_hama == "Lainnya"


def perlu_nama_segmentasi(segmentasi):
    return segmentasi == "Lainnya"