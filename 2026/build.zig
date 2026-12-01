const std = @import("std");

// based on https://github.com/SpexGuy/Zig-AoC-Template/blob/main/build.zig
// simplified and updated to handle https://ziglang.org/download/0.14.0/release-notes.html#toc-Creating-Artifacts-from-Existing-Modules

const Build = std.Build;
const CompileStep = std.Build.Step.Compile;

fn linkObject(b: *Build, c: *CompileStep) void {
    _ = b;
    _ = c;
}

pub fn build(b: *std.Build) void {
    const target = b.standardTargetOptions(.{});
    const mode = b.standardOptimizeOption(.{});

    const run_all = b.step("run_all", "Run all days");

    // Set up an exe for each day
    var day: u32 = 1;
    while (day <= 25) : (day += 1) {
        const dayString = b.fmt("day{:0>2}", .{day});
        const zigFile = b.fmt("{s}.zig", .{dayString});

        const exe = b.addExecutable(.{
            .name = dayString,
            .root_module = b.createModule(.{ // this line was added
                .root_source_file = b.path(zigFile),
                .target = target,
                .optimize = mode,
            }),
        });
        linkObject(b, exe);

        const run_cmd = b.addRunArtifact(exe);

        const run_desc = b.fmt("Run {s}", .{dayString});
        const run_step = b.step(dayString, run_desc);
        run_step.dependOn(&run_cmd.step);
        run_all.dependOn(&run_cmd.step);
    }
}
