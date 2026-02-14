import pathway as pw

bins = pw.io.fs.read(
    "data/bins/",
    format="json",
    mode="streaming"
)

overflow = bins.filter(pw.this.fill_level >= 80)

alerts = overflow.select(
    pw.this.bin_id,
    pw.this.fill_level,
    pw.this.lat,
    pw.this.lon,
    alert="OVERFLOW RISK"
)

pw.io.fs.write(
    alerts,
    "data/output/",
    format="json"
)

pw.run()