const std = @import("std");

const Record = struct {
    const Self = @This();
    k: i32,
    v: i32,

    pub fn compare(_: Self, a: Self, b: Self) bool {
        return a.v < b.v;
    }
};

fn cmpByRecord(_: void, a: Record, b: Record) bool {
    return a.compare(a, b);
}

pub fn main() !void {
    var arena: std.heap.ArenaAllocator = .init(std.heap.page_allocator);
    defer arena.deinit();
    const allocator = arena.allocator();
    const input = @embedFile("inputs/day01");

    // first build a map of input: count
    var map: std.AutoHashMap(i32, i32) = .init(allocator);

    var lines = std.mem.splitAny(u8, input, "\n");
    while (lines.next()) |line| {
        const cid = try std.fmt.parseInt(i32, line, 10);
        if (map.contains(cid)) {
            const val = map.get(cid);
            if (val != null) {
                try map.put(cid, val.? + 1);
            }
        } else {
            try map.put(cid, 1);
        }
    }

    // convert map to an arraylist of Record
    var records: std.ArrayList(Record) = .empty;
    defer records.deinit(allocator);

    var item_iterator = map.iterator();
    while (item_iterator.next()) |entry| {
        try records.append(allocator, Record{ .k = entry.key_ptr.*, .v = entry.value_ptr.* });
    }

    // convert arraylist to slice
    const records_slice = try records.toOwnedSlice(allocator);

    // sort
    std.mem.sort(Record, records_slice, {}, cmpByRecord);

    // part A
    const pa_result = records_slice[records_slice.len - 1].k * records_slice[records_slice.len - 2].k * records_slice[records_slice.len - 3].k;
    std.debug.print("partA: {}\n", .{pa_result});

    // part B
    const pb_result = records_slice[0].k * records_slice[1].k * records_slice[2].k;
    std.debug.print("partB: {}\n", .{pb_result});
}
