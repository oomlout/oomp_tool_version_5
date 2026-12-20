// Draper 8692 DIY Series stapler
// The box represents the user-supplied overall dimensions in X, Y and Z.
// Units: mm
$fn = 64;
union() {
    // Overall dimensions
    color([0.9765, 0.749, 0.0471])
    translate([0, 0, 0]) rotate([0, 0, 0])
        cube([155, 100, 24]);
}
