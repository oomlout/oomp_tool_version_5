// Stanley FATMAX FMHT0-75467 straight-jaw locking pliers, 180 mm
// The box uses the supplied width, length and thickness in X, Y and Z. Stanley specifies the 180 mm length. The jaws and handles are represented by their overall envelope.
// Units: mm
$fn = 64;
union() {
    // Overall dimensions
    color([0.9765, 0.749, 0.0471])
    translate([0, 0, 0]) rotate([0, 0, 0])
        cube([75, 180, 22]);
}
